ORDER_COLORS = [["BLACK"], ["GREY"], ["BLACK", "GREY"], None]

CREATE_COURIER_REQUIRED_FIELDS = ["login", "password"]
LOGIN_COURIER_REQUIRED_FIELDS = [
    ("login", 400),
    ("password", 504),
]

WRONG_CREDENTIALS = [
    ("wrong_login", "correct_password"),
    ("correct_login", "wrong_password"),
]

NONEXISTENT_COURIER = {
    "login": "nonexistent_login_12345",
    "password": "nonexistent_password_12345",
}

ORDER_PAYLOAD = {
    "firstName": "Naruto",
    "lastName": "Uzumaki",
    "address": "Konoha, 142 apt.",
    "metroStation": 4,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2026-08-01",
    "comment": "Saske, come back to Konoha",
}
