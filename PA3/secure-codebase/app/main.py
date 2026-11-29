# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
# Brief: ../../prompt-architecture.md; provenance: ../../.ai_logs/prompt-history.md
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import tempfile
from uuid import UUID, uuid4
from zipfile import ZipFile, ZIP_DEFLATED

from cryptography.exceptions import InvalidTag
from fastapi import Body, Depends, FastAPI, File, Header, HTTPException, Query, Request, Response, UploadFile
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import ValidationError
from sqlalchemy import create_engine, select, func
from sqlalchemy.orm import Session
from sqlalchemy.orm.exc import StaleDataError

from .auth import Principal, Verifier, authorize, can_access, principal
from .config import Settings
from .crypto import Vault
from .middleware import LimitsMiddleware
from .models import Artifact, Base, Project
from .schemas import Kind, ProjectInput, SCHEMAS


def now():
    return datetime.now(timezone.utc).isoformat()


def session_for(request: Request):
    with Session(request.app.state.engine) as session:
        yield session


def get_project(session, project_id, actor, *, write=False, manage=False):
    statement = select(Project).where(Project.id == str(project_id))
    if write:
        statement = statement.with_for_update()
    project = session.scalar(statement)
    if project is None:
        raise HTTPException(404, "Project not found")
    authorize(project, actor, manage=manage)
    return project


def get_artifact(session, project_id, kind, artifact_id):
    artifact = session.get(Artifact, str(artifact_id))
    if artifact is None or artifact.project_id != str(project_id) or artifact.kind != kind:
        raise HTTPException(404, "Artifact not found")
    return artifact


def project_json(p):
    return {k: getattr(p, k) for k in ("id", "owner_id", "title", "description", "members", "units", "created_at", "updated_at", "revision")}


def context(a, purpose):
    return f"{a.project_id}:{a.id}:{purpose}"


def artifact_json(a, vault):
    return {"id": a.id, "project_id": a.project_id, "artifact_type": a.kind,
            "metadata": json.loads(vault.open(a.encrypted_data, context(a, "metadata"))),
            "created_at": a.created_at, "updated_at": a.updated_at,
            "file": {"filename": a.filename, "sha256": a.file_hash, "size": a.file_size} if a.blob_id else None}


def touch(project):
    project.revision += 1
    project.updated_at = now()


def commit(session):
    try:
        session.commit()
    except StaleDataError:
        session.rollback()
        raise HTTPException(409, "Concurrent modification; reload and retry") from None


def validate_members(body, actor, old=None):
    members = [m.model_dump() for m in body.members]
    if old is None and actor.subject not in {m["id"] for m in members}:
        raise HTTPException(422, "Creator must be a member")
    owner = actor.subject if old is None else old.owner_id
    if owner not in {m["id"] for m in members}:
        raise HTTPException(422, "Owner must remain a member")
    previous = {} if old is None else {m["id"]: m["role"] for m in old.members}
    privileged = actor.admin or "faculty" in actor.roles
    if not privileged and any(m["role"] == "faculty" and previous.get(m["id"]) != "faculty" for m in members):
        raise HTTPException(403, "Cannot grant faculty membership")


def parse_metadata(kind, metadata):
    try:
        return SCHEMAS[kind].model_validate(metadata).model_dump(mode="json", exclude_none=True)
    except ValidationError:
        raise HTTPException(422, "Invalid artifact metadata") from None


def normalized_time(value):
    if value is None:
        return None
    if value.tzinfo is None:
        raise HTTPException(422, "Timezone required for time filters")
    return value.astimezone(timezone.utc).isoformat()


def create_app(settings=None):
    @asynccontextmanager
    async def lifespan(app):
        config = settings or Settings.from_env()
        app.state.settings = config
        app.state.verifier = Verifier(config)
        app.state.vault = Vault(config.encryption_key_path)
        config.storage_dir.mkdir(parents=True, exist_ok=True, mode=0o700)
        app.state.engine = create_engine(config.database_url, **({"connect_args": {"check_same_thread": False, "timeout": 30}} if config.database_url.startswith("sqlite") else {}))
        Base.metadata.create_all(app.state.engine)
        yield
        app.state.engine.dispose()

    app = FastAPI(title="Secure Project Artifact Indexer — PA3", lifespan=lifespan, docs_url=None, redoc_url=None, openapi_url=None)
    # Lazy settings only at startup, so importing the factory never generates keys.
    config = settings
    if config is not None:
        app.add_middleware(LimitsMiddleware, settings=config)
    else:
        # Environment config is validated before the first served request.
        app.add_middleware(LimitsMiddleware, settings=Settings.from_env())

    @app.exception_handler(InvalidTag)
    @app.exception_handler(ValueError)
    async def integrity_error(request, exc):
        return JSONResponse({"detail": "Stored data integrity failure"}, 500)

    @app.get("/healthz")
    def health():
        return {"status": "ok"}

    @app.post("/api/v1/projects", status_code=201)
    def create_project(body: ProjectInput, actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        validate_members(body, actor)
        stamp = now()
        p = Project(id=str(uuid4()), owner_id=actor.subject, **body.model_dump(), created_at=stamp, updated_at=stamp, revision=1)
        session.add(p)
        commit(session)
        return project_json(p)

    @app.get("/api/v1/projects")
    def search(keyword: str | None = Query(None, max_length=256), dept_id: str | None = Query(None, max_length=128),
               lab_id: str | None = Query(None, max_length=128), course_id: str | None = Query(None, max_length=128),
               created_after: datetime | None = None, created_before: datetime | None = None, artifact_type: Kind | None = None,
               limit: int = Query(50, ge=1, le=100), offset: int = Query(0, ge=0, le=10000),
               actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        lower, upper = normalized_time(created_after), normalized_time(created_before)
        if lower and upper and lower > upper:
            raise HTTPException(422, "Invalid time range")
        statement = select(Project).order_by(Project.created_at, Project.id)
        if keyword:
            statement = statement.where(Project.title.icontains(keyword, autoescape=True) | Project.description.icontains(keyword, autoescape=True))
        if lower:
            statement = statement.where(Project.created_at >= lower)
        if upper:
            statement = statement.where(Project.created_at <= upper)
        if artifact_type:
            statement = statement.where(Project.id.in_(select(Artifact.project_id).where(Artifact.kind == artifact_type)))
        result, skipped = [], 0
        # Yield rows in batches; paginate AFTER object policy and affiliation filters.
        for p in session.scalars(statement.execution_options(yield_per=100)):
            if not can_access(p, actor):
                continue
            if any(unit_id and not any(u["type"] == kind and u["id"] == unit_id for u in p.units)
                   for kind, unit_id in (("department", dept_id), ("lab", lab_id), ("course", course_id))):
                continue
            if skipped < offset:
                skipped += 1
                continue
            result.append(project_json(p))
            if len(result) == limit:
                break
        return result

    @app.get("/api/v1/projects/{project_id}")
    def read_project(project_id: UUID, response: Response, actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        p = get_project(session, project_id, actor)
        response.headers["ETag"] = f'"{p.revision}"'
        return project_json(p)

    @app.put("/api/v1/projects/{project_id}")
    def update_project(project_id: UUID, body: ProjectInput, response: Response, if_match: str | None = Header(None),
                       actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        p = get_project(session, project_id, actor, write=True)
        if if_match is None:
            raise HTTPException(428, "If-Match revision required")
        if if_match != f'"{p.revision}"':
            raise HTTPException(412, "Stale revision")
        if [m.model_dump() for m in body.members] != p.members:
            authorize(p, actor, manage=True)
        validate_members(body, actor, p)
        for key, value in body.model_dump().items():
            setattr(p, key, value)
        touch(p)
        commit(session)
        response.headers["ETag"] = f'"{p.revision}"'
        return project_json(p)

    def unlink_blob(blob_id):
        if blob_id:
            (app.state.settings.storage_dir / str(UUID(blob_id))).unlink(missing_ok=True)

    @app.delete("/api/v1/projects/{project_id}", status_code=204)
    def delete_project(project_id: UUID, actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        p = get_project(session, project_id, actor, write=True, manage=True)
        artifacts = session.scalars(select(Artifact).where(Artifact.project_id == p.id)).all()
        blobs = [a.blob_id for a in artifacts]
        for a in artifacts:
            session.delete(a)
        session.delete(p)
        commit(session)
        for blob in blobs:
            unlink_blob(blob)
        return Response(status_code=204)

    @app.get("/api/v1/projects/{project_id}/artifacts")
    def all_artifacts(project_id: UUID, actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        p = get_project(session, project_id, actor)
        return [artifact_json(a, app.state.vault) for a in session.scalars(select(Artifact).where(Artifact.project_id == p.id).order_by(Artifact.id))]

    def plaintext(a):
        if not a.blob_id:
            raise HTTPException(404, "File not found")
        path = app.state.settings.storage_dir / str(UUID(a.blob_id))
        try:
            with path.open("rb") as source:
                encrypted = source.read(app.state.settings.max_file_bytes + 33)
        except FileNotFoundError:
            raise HTTPException(500, "Stored file unavailable") from None
        if len(encrypted) > app.state.settings.max_file_bytes + 32:
            raise HTTPException(500, "Stored file exceeds limit")
        data = app.state.vault.open(encrypted, context(a, "file"))
        if len(data) != a.file_size or sha256(data).hexdigest() != a.file_hash:
            raise HTTPException(500, "Stored file integrity failure")
        return data

    @app.get("/api/v1/projects/{project_id}/artifacts/manuscripts/download")
    def download_zip(project_id: UUID, actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        p = get_project(session, project_id, actor)
        artifacts = session.scalars(select(Artifact).where(Artifact.project_id == p.id, Artifact.kind == "manuscripts", Artifact.blob_id.is_not(None))).all()
        if sum(a.file_size or 0 for a in artifacts) > app.state.settings.max_archive_bytes:
            raise HTTPException(413, "Archive limit exceeded")
        output = tempfile.SpooledTemporaryFile(max_size=1024 * 1024)
        try:
            with ZipFile(output, "w", ZIP_DEFLATED) as archive:
                for a in artifacts:
                    archive.writestr(f"{a.id}/{a.filename}", plaintext(a))
            output.seek(0)
        except Exception:
            output.close()
            raise
        def chunks():
            try:
                while block := output.read(65536):
                    yield block
            finally:
                output.close()
        return StreamingResponse(chunks(), media_type="application/zip", headers={"Content-Disposition": 'attachment; filename="manuscripts.zip"'})

    @app.post("/api/v1/projects/{project_id}/artifacts/{artifact_type}/", status_code=201)
    def add_artifact(project_id: UUID, artifact_type: Kind, metadata: dict = Body(...), actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        p = get_project(session, project_id, actor, write=True)
        data = parse_metadata(artifact_type, metadata)
        count = session.scalar(select(func.count()).select_from(Artifact).where(Artifact.project_id == p.id))
        if count >= app.state.settings.max_artifacts:
            raise HTTPException(409, "Artifact count limit reached")
        stamp = now()
        a = Artifact(id=str(uuid4()), project_id=p.id, kind=artifact_type, created_at=stamp, updated_at=stamp)
        a.encrypted_data = app.state.vault.seal(json.dumps(data).encode(), context(a, "metadata"))
        session.add(a)
        touch(p)
        commit(session)
        return artifact_json(a, app.state.vault)

    @app.get("/api/v1/projects/{project_id}/artifacts/{artifact_type}/")
    def list_artifacts(project_id: UUID, artifact_type: Kind, actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        p = get_project(session, project_id, actor)
        return [artifact_json(a, app.state.vault) for a in session.scalars(select(Artifact).where(Artifact.project_id == p.id, Artifact.kind == artifact_type).order_by(Artifact.id))]

    @app.get("/api/v1/projects/{project_id}/artifacts/{artifact_type}/{artifact_id}")
    def read_artifact(project_id: UUID, artifact_type: Kind, artifact_id: UUID, actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        get_project(session, project_id, actor)
        return artifact_json(get_artifact(session, project_id, artifact_type, artifact_id), app.state.vault)

    @app.put("/api/v1/projects/{project_id}/artifacts/{artifact_type}/{artifact_id}")
    def update_artifact(project_id: UUID, artifact_type: Kind, artifact_id: UUID, metadata: dict = Body(...), actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        p = get_project(session, project_id, actor, write=True)
        a = get_artifact(session, project_id, artifact_type, artifact_id)
        data = parse_metadata(artifact_type, metadata)
        a.encrypted_data = app.state.vault.seal(json.dumps(data).encode(), context(a, "metadata"))
        a.updated_at = now()
        touch(p)
        commit(session)
        return artifact_json(a, app.state.vault)

    @app.delete("/api/v1/projects/{project_id}/artifacts/{artifact_type}/{artifact_id}", status_code=204)
    def delete_artifact(project_id: UUID, artifact_type: Kind, artifact_id: UUID, actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        p = get_project(session, project_id, actor, write=True)
        a = get_artifact(session, project_id, artifact_type, artifact_id)
        old_blob = a.blob_id
        session.delete(a)
        touch(p)
        commit(session)
        unlink_blob(old_blob)
        return Response(status_code=204)

    @app.post("/api/v1/projects/{project_id}/artifacts/manuscripts/{artifact_id}/file")
    async def upload(project_id: UUID, artifact_id: UUID, file: UploadFile = File(...), actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        p = get_project(session, project_id, actor, write=True)
        a = get_artifact(session, project_id, "manuscripts", artifact_id)
        config = app.state.settings
        name = (file.filename or "manuscript.bin").replace("\\", "/").split("/")[-1]
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._ -]{0,127}", name):
            raise HTTPException(422, "Invalid attachment filename")
        content = bytearray()
        try:
            while block := await file.read(65536):
                if len(content) + len(block) > config.max_file_bytes:
                    raise HTTPException(413, "Upload limit exceeded")
                content.extend(block)
        finally:
            await file.close()
        used = session.scalar(select(func.coalesce(func.sum(Artifact.file_size), 0)).where(Artifact.project_id == p.id))
        if used - (a.file_size or 0) + len(content) > config.max_project_bytes:
            raise HTTPException(413, "Project storage limit exceeded")
        new_blob = str(uuid4())
        target = config.storage_dir / new_blob
        fd, staging = tempfile.mkstemp(prefix=".upload-", dir=config.storage_dir)
        old_blob = a.blob_id
        try:
            with os.fdopen(fd, "wb") as output:
                output.write(app.state.vault.seal(bytes(content), context(a, "file")))
                output.flush()
                os.fsync(output.fileno())
            os.replace(staging, target)
            a.blob_id, a.filename = new_blob, name
            a.file_hash, a.file_size, a.updated_at = sha256(content).hexdigest(), len(content), now()
            touch(p)
            commit(session)
        except Exception:
            session.rollback()
            Path(staging).unlink(missing_ok=True)
            target.unlink(missing_ok=True)
            raise
        unlink_blob(old_blob)
        return artifact_json(a, app.state.vault)

    @app.get("/api/v1/projects/{project_id}/artifacts/manuscripts/{artifact_id}/file")
    def download(project_id: UUID, artifact_id: UUID, actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        get_project(session, project_id, actor)
        a = get_artifact(session, project_id, "manuscripts", artifact_id)
        return Response(plaintext(a), media_type="application/octet-stream", headers={"Content-Disposition": f'attachment; filename="{a.filename}"'})

    @app.delete("/api/v1/projects/{project_id}/artifacts/manuscripts/{artifact_id}/file", status_code=204)
    def delete_file(project_id: UUID, artifact_id: UUID, actor: Principal = Depends(principal), session: Session = Depends(session_for)):
        p = get_project(session, project_id, actor, write=True)
        a = get_artifact(session, project_id, "manuscripts", artifact_id)
        old_blob = a.blob_id
        a.blob_id = a.filename = a.file_hash = a.file_size = None
        a.updated_at = now()
        touch(p)
        commit(session)
        unlink_blob(old_blob)
        return Response(status_code=204)

    return app
