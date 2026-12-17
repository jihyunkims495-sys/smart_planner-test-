import asyncio
import os

from fastapi.testclient import TestClient


def test_app_starts_and_exposes_planner_api(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", os.environ["SMART_PLANNER_TEST_DATABASE_URL"])

    from main import app

    # Psycopg's async connections require a selector event loop on Windows.
    with TestClient(app, backend_options={"loop_factory": asyncio.SelectorEventLoop}) as client:
        response = client.get("/openapi.json")

    assert response.status_code == 200
    assert "post" in response.json()["paths"]["/v1/planner/plans"]
