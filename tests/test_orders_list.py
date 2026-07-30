import allure


@allure.suite("Orders")
@allure.title("Orders list")
class TestOrdersList:
    @allure.title("Orders list returns orders")
    def test_get_orders_returns_orders_list(self, api_client):
        response = api_client.get_orders()

        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
