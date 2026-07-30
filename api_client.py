import allure
import requests

from helpers import generate_courier_payload
from urls import CREATE_COURIER_URL, DELETE_COURIER_URL, LOGIN_COURIER_URL, ORDERS_URL


class ScooterApiClient:
    timeout = 70

    @allure.step("Create courier")
    def create_courier(self, payload):
        return requests.post(CREATE_COURIER_URL, data=payload, timeout=self.timeout)

    @allure.step("Login courier")
    def login_courier(self, payload):
        return requests.post(LOGIN_COURIER_URL, data=payload, timeout=self.timeout)

    @allure.step("Delete courier")
    def delete_courier(self, courier_id):
        return requests.delete(f"{DELETE_COURIER_URL}/{courier_id}", timeout=self.timeout)

    @allure.step("Create order")
    def create_order(self, payload):
        return requests.post(ORDERS_URL, json=payload, timeout=self.timeout)

    @allure.step("Get orders")
    def get_orders(self):
        return requests.get(ORDERS_URL, timeout=self.timeout)

    @allure.step("Register new courier and return login, password and first name")
    def register_new_courier_and_return_login_password(self):
        payload = generate_courier_payload()
        response = self.create_courier(payload)

        if response.status_code == 201:
            return [payload["login"], payload["password"], payload["firstName"]]

        return []
