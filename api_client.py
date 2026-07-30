import requests

from urls import CREATE_COURIER_URL, DELETE_COURIER_URL, LOGIN_COURIER_URL, ORDERS_URL


class ScooterApiClient:
    timeout = 70

    def create_courier(self, payload):
        return requests.post(CREATE_COURIER_URL, data=payload, timeout=self.timeout)

    def login_courier(self, payload):
        return requests.post(LOGIN_COURIER_URL, data=payload, timeout=self.timeout)

    def delete_courier(self, courier_id):
        return requests.delete(f"{DELETE_COURIER_URL}/{courier_id}", timeout=self.timeout)

    def create_order(self, payload):
        return requests.post(ORDERS_URL, json=payload, timeout=self.timeout)

    def get_orders(self):
        return requests.get(ORDERS_URL, timeout=self.timeout)
