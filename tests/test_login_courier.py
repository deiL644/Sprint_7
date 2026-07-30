import allure

from data import (
    COURIER_NOT_FOUND_MESSAGE,
    LOGIN_MISSING_PASSWORD_MESSAGE,
    LOGIN_REQUIRED_FIELD_MESSAGE,
    NONEXISTENT_COURIER,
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

    @allure.title("Login without login returns error")
    def test_login_courier_without_login_returns_error(self, api_client, registered_courier):
        response = api_client.login_courier({"password": registered_courier["password"]})

        assert response.status_code == 400
        assert response.json()["message"] == LOGIN_REQUIRED_FIELD_MESSAGE

    @allure.title("Login without password returns error")
    def test_login_courier_without_password_returns_error(
        self, api_client, registered_courier
    ):
        response = api_client.login_courier({"login": registered_courier["login"]})

        assert response.status_code == 504
        assert response.text == LOGIN_MISSING_PASSWORD_MESSAGE

    @allure.title("Wrong login returns error")
    def test_login_courier_with_wrong_login_returns_error(
        self, api_client, registered_courier
    ):
        response = api_client.login_courier(
            {
                "login": "wrong_login",
                "password": registered_courier["password"],
            }
        )

        assert response.status_code == 404
        assert response.json()["message"] == COURIER_NOT_FOUND_MESSAGE

    @allure.title("Wrong password returns error")
    def test_login_courier_with_wrong_password_returns_error(
        self, api_client, registered_courier
    ):
        response = api_client.login_courier(
            {
                "login": registered_courier["login"],
                "password": "wrong_password",
            }
        )

        assert response.status_code == 404
        assert response.json()["message"] == COURIER_NOT_FOUND_MESSAGE

    @allure.title("Nonexistent courier returns error")
    def test_login_nonexistent_courier_returns_error(self, api_client):
        response = api_client.login_courier(NONEXISTENT_COURIER)

        assert response.status_code == 404
        assert response.json()["message"] == COURIER_NOT_FOUND_MESSAGE
