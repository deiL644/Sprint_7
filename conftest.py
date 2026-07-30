import pytest

from api_client import ScooterApiClient
from helpers import generate_courier_payload


def delete_courier(api_client, courier):
    login_response = api_client.login_courier(
        {
            "login": courier["login"],
            "password": courier["password"],
        }
    )

    if login_response.status_code == 200:
        api_client.delete_courier(login_response.json()["id"])


@pytest.fixture
def api_client():
    return ScooterApiClient()


@pytest.fixture
def courier_cleanup(api_client):
    couriers = []

    yield couriers

    for courier in couriers:
        delete_courier(api_client, courier)


@pytest.fixture
def registered_courier(api_client):
    courier = generate_courier_payload()
    api_client.create_courier(courier)

    yield courier

    delete_courier(api_client, courier)
