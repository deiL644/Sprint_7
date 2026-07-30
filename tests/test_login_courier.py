import allure
import pytest

from data import (
    LOGIN_COURIER_REQUIRED_FIELDS,
    NONEXISTENT_COURIER,
    WRONG_CREDENTIALS,
)


@allure.suite("Courier")
@allure.title("Login courier")
class TestLoginCourier:
    @allure.title("Courier can log in")
    def test_login_courier_success(self, api_client, registered_courier):
        response = api_client.login_courier(
            {
                "login": registered_courier["login"],
                "password": registered_courier["password"],
            }
        )

        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)

    @allure.title("Required fields must be passed to login courier")
    @pytest.mark.parametrize("missing_field, expected_status", LOGIN_COURIER_REQUIRED_FIELDS)
    def test_login_courier_without_required_field_returns_error(
        self, api_client, registered_courier, missing_field, expected_status
    ):
        payload = {
            "login": registered_courier["login"],
            "password": registered_courier["password"],
        }
        payload.pop(missing_field)

        response = api_client.login_courier(payload)

        assert response.status_code == expected_status
        if response.headers.get("Content-Type") == "application/json; charset=utf-8":
            assert "message" in response.json()
        else:
            assert response.text

    @allure.title("Wrong login or password returns error")
    @pytest.mark.parametrize("login, password", WRONG_CREDENTIALS)
    def test_login_courier_with_wrong_credentials_returns_error(
        self, api_client, registered_courier, login, password
    ):
        payload = {
            "login": registered_courier["login"] if login == "correct_login" else login,
            "password": (
                registered_courier["password"]
                if password == "correct_password"
                else password
            ),
        }

        response = api_client.login_courier(payload)

        assert response.status_code == 404
        assert "message" in response.json()

    @allure.title("Nonexistent courier returns error")
    def test_login_nonexistent_courier_returns_error(self, api_client):
        response = api_client.login_courier(NONEXISTENT_COURIER)

        assert response.status_code == 404
        assert "message" in response.json()
