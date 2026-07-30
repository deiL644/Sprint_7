ORDER_COLORS = [["BLACK"], ["GREY"], ["BLACK", "GREY"], None]

CREATE_COURIER_REQUIRED_FIELDS = [
    ("login", "Недостаточно данных для создания учетной записи"),
    ("password", "Недостаточно данных для создания учетной записи"),
]
COURIER_DUPLICATE_MESSAGE = "Этот логин уже используется. Попробуйте другой."
LOGIN_REQUIRED_FIELD_MESSAGE = "Недостаточно данных для входа"
LOGIN_MISSING_PASSWORD_MESSAGE = "Service unavailable"
COURIER_NOT_FOUND_MESSAGE = "Учетная запись не найдена"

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
