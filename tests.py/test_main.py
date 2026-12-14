
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert "Welcome to Sheryians AI School Guys" in response.json()


def test_prediction_endpoint():
    payload = {
        "age": 22,
        "gender": "Female",
        "country": "India",
        "academic_level": "Undergraduate",
        "most_used_platform": "Instagram",
        "purpose_of_use": "Education",
        "avg_daily_usage_hours": 4.5,
        "daily_unlocks": 50,
        "study_hours": 5,
        "physical_activity_hours": 1.5,
        "sleep_hours_per_night": 7,
        "stress_level": "Medium"
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    result = response.json()

    assert "predicted_mental_health_score" in result
    assert isinstance(
        result["predicted_mental_health_score"], (int, float)
    )


def test_invalid_age():
    payload = {
        "age": 5,
        "gender": "Female",
        "country": "India",
        "academic_level": "Undergraduate",
        "most_used_platform": "Instagram",
        "purpose_of_use": "Education",
        "avg_daily_usage_hours": 4.5,
        "daily_unlocks": 50,
        "study_hours": 5,
        "physical_activity_hours": 1.5,
        "sleep_hours_per_night": 7,
        "stress_level": "Medium"
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


def test_invalid_gender():
    payload = {
        "age": 22,
        "gender": "Unknown",
        "country": "India",
        "academic_level": "Undergraduate",
        "most_used_platform": "Instagram",
        "purpose_of_use": "Education",
        "avg_daily_usage_hours": 4.5,
        "daily_unlocks": 50,
        "study_hours": 5,
        "physical_activity_hours": 1.5,
        "sleep_hours_per_night": 7,
        "stress_level": "Medium"
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422
