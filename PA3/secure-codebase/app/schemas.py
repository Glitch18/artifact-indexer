# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
from datetime import datetime, timezone
from typing import Annotated, Literal
from pydantic import BaseModel, ConfigDict, Field, HttpUrl, field_validator, model_validator

Name = Annotated[str, Field(min_length=1, max_length=256, strict=True)]
Subject = Annotated[str, Field(pattern=r"^[A-Za-z0-9_.@:-]{1,128}$", strict=True)]
Kind = Literal["manuscripts", "videos", "repositories"]


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True, allow_inf_nan=False)


class Member(Strict):
    id: Subject
    role: Literal["student", "faculty"]


class Unit(Strict):
    type: Literal["lab", "department", "course"]
    id: Annotated[str, Field(min_length=1, max_length=128, strict=True)]


class ProjectInput(Strict):
    title: Name
    description: Annotated[str, Field(max_length=10000, strict=True)] = ""
    members: list[Member] = Field(min_length=1, max_length=100)
    units: list[Unit] = Field(min_length=1, max_length=30)

    @model_validator(mode="after")
    def distinct(self):
        if len({m.id for m in self.members}) != len(self.members):
            raise ValueError("Duplicate member")
        if len({(u.type, u.id) for u in self.units}) != len(self.units):
            raise ValueError("Duplicate affiliation")
        return self


class Manuscript(Strict):
    title: Name
    abstract: Annotated[str, Field(max_length=10000, strict=True)] = ""
    authors: list[Name] = Field(default_factory=list, max_length=100)
    keywords: list[Name] = Field(default_factory=list, max_length=50)
    year: Annotated[int, Field(ge=1000, le=2100, strict=True)] | None = None
    publisher: Annotated[str, Field(max_length=256, strict=True)] = ""


class Repository(Strict):
    repo_url: HttpUrl
    target_branch: Name = "main"
    primary_tech_stack: Annotated[str, Field(max_length=256, strict=True)] = ""
    total_commit_count: Annotated[int, Field(ge=0, le=2147483647, strict=True)] = 0
    latest_commit_timestamp: datetime | None = None

    @field_validator("latest_commit_timestamp")
    @classmethod
    def utc(cls, value):
        if value is not None:
            if value.tzinfo is None:
                raise ValueError("Timezone required")
            return value.astimezone(timezone.utc)
        return value


class Video(Strict):
    video_url: HttpUrl
    thumbnail_url: HttpUrl | None = None
    duration: Annotated[float, Field(ge=0, le=86400, strict=True)] = 0
    description: Annotated[str, Field(max_length=10000, strict=True)] = ""


SCHEMAS = {"manuscripts": Manuscript, "repositories": Repository, "videos": Video}
