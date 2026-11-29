import pytest
from flask import Flask

from app.utils.validation import payload


@pytest.fixture()
def request_app():
    app = Flask(__name__)
    app.config["TESTING"] = True
    return app


def test_payload_rejects_missing_json_body(request_app):
    with request_app.test_request_context("/example", method="POST"):
        data, error = payload()
        assert data is None
        response, status = error
        assert status == 400
        assert response.get_json()["error"] == "A JSON request body is required."


def test_payload_rejects_non_object_json(request_app):
    with request_app.test_request_context("/example", method="POST", json=["not", "an", "object"]):
        data, error = payload()
        assert data is None
        assert error[1] == 400


def test_payload_reports_missing_required_fields(request_app):
    with request_app.test_request_context("/example", method="POST", json={"email": "person@example.test"}):
        data, error = payload(("email", "password"))
        assert data is None
        response, status = error
        assert status == 400
        assert "password" in response.get_json()["error"]


def test_payload_accepts_complete_object(request_app):
    with request_app.test_request_context("/example", method="POST", json={"email": "person@example.test", "password": "secret"}):
        data, error = payload(("email", "password"))
        assert error is None
        assert data["email"] == "person@example.test"
