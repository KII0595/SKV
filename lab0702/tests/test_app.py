from app import app


def test_environment_from_variable(monkeypatch):
    monkeypatch.setenv("ENVIRONMENT", "staging")
    assert app.test_client().get("/").get_json()["environment"] == "staging"


def test_version_from_variable(monkeypatch):
    monkeypatch.setenv("APP_VERSION", "1.0.1")
    assert app.test_client().get("/version").get_json() == {"version": "1.0.1"}
