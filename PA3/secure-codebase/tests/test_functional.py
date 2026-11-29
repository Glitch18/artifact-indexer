# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
import pytest


@pytest.mark.parametrize("kind,metadata", [
    ("manuscripts", {"title": "A paper", "authors": ["Alice"], "year": 2026}),
    ("videos", {"video_url": "https://example.org/video", "duration": 120}),
    ("repositories", {"repo_url": "https://example.org/lab/robot", "total_commit_count": 17}),
])
def test_artifact_lifecycle(client, project, kind, metadata):
    root = f"/api/v1/projects/{project['id']}/artifacts/{kind}"
    response = client.post(root + "/", json=metadata)
    assert response.status_code == 201, response.text
    artifact = response.json()
    path = root + "/" + artifact["id"]
    assert client.get(path).json() == artifact
    assert artifact in client.get(root + "/").json()
    assert client.put(path, json=metadata).status_code == 200
    assert client.delete(path).status_code == 204
    assert client.get(path).status_code == 404


def test_search_and_etag(client, project, payload):
    pid = project["id"]
    path = f"/api/v1/projects/{pid}"
    assert client.get(path).headers["ETag"] == '"1"'
    assert client.put(path, json={**payload, "title": "Revised"}, headers={"If-Match": '"1"'}).json()["revision"] == 2
    for params in ({"keyword": "revised"}, {"course_id": "CS763"}, {"created_after": "2020-01-01T00:00:00Z"}):
        assert pid in {p["id"] for p in client.get("/api/v1/projects", params=params).json()}
    assert client.get("/api/v1/projects", params={"course_id": "other"}).json() == []
    assert client.get("/api/v1/projects", params={"created_after": "2020-01-01"}).status_code == 422
    assert client.get("/api/v1/projects", params={"limit": 101}).status_code == 422
