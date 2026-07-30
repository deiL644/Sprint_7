import allure
import pytest

from data import CREATE_COURIER_REQUIRED_FIELDS


@allure.suite("Courier")
@allure.title("Create courier")
class TestCreateCourier:
    @allure.title("Courier can be created")
    def test_create_courier_success(self, api_client, courier_payload):
        response = api_client.create_courier(courier_payload)

        try:
            assert response.status_code == 201
            assert response.json() == {"ok": True}
        finally:
            login_response = api_client.login_courier(
                {
                    "login": courier_payload["login"],
                    "password": courier_payload["password"],
                }
            )

            if login_response.status_code == 200:
                api_client.delete_courier(login_response.json()["id"])

    @allure.title("Cannot create two couriers with same login")
    def test_create_duplicate_courier_returns_error(self, api_client, registered_courier):
        response = api_client.create_courier(registered_courier)

        assert response.status_code == 409
        assert "message" in response.json()

    @allure.title("Required fields must be passed to create courier")
    @pytest.mark.parametrize("missing_field", CREATE_COURIER_REQUIRED_FIELDS)
    def test_create_courier_without_required_field_returns_error(
        self, api_client, courier_payload, missing_field
    ):
        courier_payload.pop(missing_field)

        response = api_client.create_courier(courier_payload)

        assert response.status_code == 400
        assert "message" in response.json()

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
        assert "message" in response.json()
