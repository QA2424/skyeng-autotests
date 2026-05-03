import pytest
import allure
from api.client import get_schedule


@pytest.mark.api
@allure.title("Get schedule - success")
def test_get_schedule_success():
    payload = {
        "from": "2026-04-27T00:00:00+03:00",
        "till": "2026-05-04T00:00:00+03:00",
        "onlyTypes": []
    }

    resp = get_schedule(payload)

    assert resp.status_code == 200
    assert "data" in resp.json()


@pytest.mark.api
@allure.title("Get schedule - empty payload")
def test_get_schedule_empty():
    resp = get_schedule({})

    assert resp.status_code in (400, 422)


@pytest.mark.api
@allure.title("Get schedule - invalid date")
def test_get_schedule_invalid_date():
    payload = {
        "from": "wrong",
        "till": "wrong"
    }

    resp = get_schedule(payload)

    assert resp.status_code in (400, 422)


@pytest.mark.api
@allure.title("Unauthorized request (no token)")
def test_no_token():
    resp = get_schedule(
        {
            "from": "2026-04-27T00:00:00+03:00",
            "till": "2026-05-04T00:00:00+03:00"
        },
        token=""
    )

    assert resp.status_code in (401, 403)


@pytest.mark.api
@allure.title("Schedule structure check")
def test_schedule_structure():
    payload = {
        "from": "2026-04-27T00:00:00+03:00",
        "till": "2026-05-04T00:00:00+03:00"
    }

    resp = get_schedule(payload)

    assert resp.status_code == 200
    data = resp.json()

    assert "data" in data
    assert isinstance(data["data"], dict)
