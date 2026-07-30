import allure
import pytest

from data import CREATE_COURIER_REQUIRED_FIELDS, COURIER_DUPLICATE_MESSAGE
from helpers import generate_courier_payload


@allure.suite("Courier")
@allure.title("Create courier")
class TestCreateCourier:
    @allure.title("Courier can be created")
    def test_create_courier_success(self, api_client, courier_cleanup):
        courier_payload = generate_courier_payload()
        response = api_client.create_courier(courier_payload)
        courier_cleanup.append(courier_payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Cannot create two couriers with same login")
    def test_create_duplicate_courier_returns_error(self, api_client, registered_courier):
        response = api_client.create_courier(registered_courier)

        assert response.status_code == 409
        assert response.json()["message"] == COURIER_DUPLICATE_MESSAGE

    @allure.title("Required fields must be passed to create courier")
    @pytest.mark.parametrize("missing_field, expected_message", CREATE_COURIER_REQUIRED_FIELDS)
    def test_create_courier_without_required_field_returns_error(
        self, api_client, missing_field, expected_message
    ):
        courier_payload = generate_courier_payload()
        courier_payload.pop(missing_field)

        response = api_client.create_courier(courier_payload)

        assert response.status_code == 400
        assert response.json()["message"] == expected_message

    @allure.title("Existing login returns conflict error")
    def test_create_courier_with_existing_login_returns_error(
        self, api_client, registered_courier
    ):
        payload = {
            "login": registered_courier["login"],
            "password": "another_password",
            "firstName": "another_name",
        }

        response = api_client.create_courier(payload)

        assert response.status_code == 409
        assert response.json()["message"] == COURIER_DUPLICATE_MESSAGE
