import allure
import pytest

from data import ORDER_COLORS
from helpers import generate_order_payload


@allure.suite("Orders")
@allure.title("Create order")
class TestCreateOrder:
    @allure.title("Order can be created with different color options")
    @pytest.mark.parametrize("color", ORDER_COLORS)
    def test_create_order_returns_track(self, api_client, color):
        payload = generate_order_payload(color)

        response = api_client.create_order(payload)

        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
