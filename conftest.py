import pytest

from api_client import ScooterApiClient
from helpers import generate_courier_payload, register_new_courier_and_return_login_password


@pytest.fixture
def api_client():
    return ScooterApiClient()


@pytest.fixture
def courier_payload():
    return generate_courier_payload()


@pytest.fixture
def registered_courier(api_client):
    login_password = register_new_courier_and_return_login_password()
    assert login_password
    courier = {
        "login": login_password[0],
        "password": login_password[1],
        "firstName": login_password[2],
    }

    yield courier

    login_response = api_client.login_courier(
        {
            "login": courier["login"],
            "password": courier["password"],
        }
    )

    if login_response.status_code == 200:
        api_client.delete_courier(login_response.json()["id"])
