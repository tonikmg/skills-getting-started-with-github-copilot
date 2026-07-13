import pytest
from fastapi.testclient import TestClient

from src.app import app, activities


@pytest.fixture(autouse=True)
def reset_activities():
    activities["Chess Club"]["participants"] = [
        "michael@mergington.edu",
        "daniel@mergington.edu",
    ]
    yield
    activities["Chess Club"]["participants"] = [
        "michael@mergington.edu",
        "daniel@mergington.edu",
    ]


client = TestClient(app)


def test_student_cannot_sign_up_twice_for_same_activity():
    first_response = client.post(
        "/activities/Chess Club/signup?email=student@mergington.edu"
    )
    assert first_response.status_code == 200

    second_response = client.post(
        "/activities/Chess Club/signup?email=student@mergington.edu"
    )
    assert second_response.status_code == 400
    assert second_response.json()["detail"] == "Student already signed up for this activity"
