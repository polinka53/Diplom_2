import uuid

from data.user_data import (
    DEFAULT_PASSWORD,
    DEFAULT_USER_NAME_PREFIX,
    TEST_EMAIL_PREFIX,
    TEST_EMAIL_DOMAIN,
)


def generate_user_data():
    uniq = uuid.uuid4().hex[:10]
    return {
        "email": f"{TEST_EMAIL_PREFIX}{uniq}{TEST_EMAIL_DOMAIN}",
        "password": DEFAULT_PASSWORD,
        "name": f"{DEFAULT_USER_NAME_PREFIX}{uniq}",
    }