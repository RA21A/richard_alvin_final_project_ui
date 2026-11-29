import os

import pytest

from playwright.sync_api import expect

from pages.login_page import LoginPage

# ==========================
# ACCOUNT FIXTURE
# ==========================


@pytest.fixture
def account():

    user = {
        "name": os.getenv("AE_NAME", ""),
        "email": os.getenv("AE_EMAIL", ""),
        "password": os.getenv("AE_PASSWORD", ""),
    }

    required_variables = {
        "name": "AE_NAME",
        "email": "AE_EMAIL",
        "password": "AE_PASSWORD",
    }

    missing_variables = [
        env_name
        for field, env_name in required_variables.items()
        if not user[field].strip()
    ]

    if missing_variables:
        pytest.fail(
            "Missing test account environment variables: "
            + ", ".join(missing_variables),
            pytrace=False,
        )

    return user.copy()


# ==========================
# LOGIN FIXTURE
# ==========================


@pytest.fixture
def login(home_page, account):

    login_page = LoginPage(home_page)

    login_page.click_button_signup_login()

    expect(login_page.login_heading()).to_be_visible()

    login_page.login(account["email"], account["password"])

    expect(login_page.validate_name(account["name"])).to_be_visible()

    return home_page
