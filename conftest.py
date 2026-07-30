import pytest

from api_client import ScooterApiClient


@pytest.fixture
def api_client():
    return ScooterApiClient()


@pytest.fixture
def courier_cleanup(api_client):
    couriers = []

    yield couriers

    for courier in couriers:
        login_response = api_client.login_courier(
            {
                "login": courier["login"],
                "password": courier["password"],
            }
        )

        if login_response.status_code == 200:
            api_client.delete_courier(login_response.json()["id"])


@pytest.fixture
def registered_courier(api_client):
    login_password = api_client.register_new_courier_and_return_login_password()
    if not login_password:
        raise RuntimeError("Courier was not created")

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
