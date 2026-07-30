import random
import string

import requests

from data import ORDER_PAYLOAD
from urls import CREATE_COURIER_URL


def generate_random_string(length=10):
    return "".join(random.choice(string.ascii_lowercase) for _ in range(length))


def generate_courier_payload():
    return {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string(),
    }


def register_new_courier_and_return_login_password():
    payload = generate_courier_payload()
    response = requests.post(CREATE_COURIER_URL, data=payload, timeout=15)

    if response.status_code == 201:
        return [payload["login"], payload["password"], payload["firstName"]]

    return []


def generate_order_payload(color=None):
    payload = ORDER_PAYLOAD.copy()

    if color is not None:
        payload["color"] = color

    return payload
