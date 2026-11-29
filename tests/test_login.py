import uuid

import allure
import pytest

from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.logout_page import LogoutPage

from data.automation_exercise_data import LOGIN_DATA

pytestmark = [pytest.mark.login, pytest.mark.regression]


# ==========================
# POSITIVE LOGIN TEST
# ==========================


@pytest.mark.smoke
@pytest.mark.positive
@allure.feature("Login")
@allure.story("Positive Login Testing")
@allure.title("TC-LOGIN-001 - Login with valid credentials")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_using_valid_data(home_page, account):

    login_page = LoginPage(home_page)
    logout_page = LogoutPage(home_page)

    with allure.step("Open login page"):

        login_page.click_button_signup_login()

        expect(login_page.login_heading()).to_be_visible()

    with allure.step("Login using valid credentials"):

        login_page.login(account["email"], account["password"])

    with allure.step("Verify successful login"):

        expect(login_page.validate_name(account["name"])).to_be_visible()

        expect(logout_page.button_logout()).to_be_visible()


# ==========================
# NEGATIVE LOGIN TEST 01
# ==========================


@pytest.mark.negative
@allure.feature("Login")
@allure.story("Negative Login Testing")
@allure.title("TC-LOGIN-002 - Login with invalid password")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_using_valid_email_invalid_password(home_page, account):

    login_page = LoginPage(home_page)
    logout_page = LogoutPage(home_page)

    with allure.step("Open login page"):

        login_page.click_button_signup_login()

        expect(login_page.login_heading()).to_be_visible()

    with allure.step("Login using incorrect password"):

        login_page.login(account["email"], account["password"] + "-invalid")

    with allure.step("Verify login error message"):

        expect(login_page.error_message()).to_be_visible()

        expect(login_page.login_heading()).to_be_visible()

    with allure.step("Verify user is not authenticated"):

        expect(login_page.logged_in_indicator()).not_to_be_visible()

        expect(logout_page.button_logout()).not_to_be_visible()


# ==========================
# NEGATIVE LOGIN TEST 02
# ==========================


@pytest.mark.negative
@allure.feature("Login")
@allure.story("Negative Login Testing")
@allure.title("TC-LOGIN-003 - Login with unregistered email")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_using_unregistered_email(home_page):

    login_page = LoginPage(home_page)
    logout_page = LogoutPage(home_page)

    invalid_email = f"qa-{uuid.uuid4().hex}@example.com"

    invalid_password = LOGIN_DATA["unregistered_user"]["password"]

    with allure.step("Open login page"):

        login_page.click_button_signup_login()

        expect(login_page.login_heading()).to_be_visible()

    with allure.step("Login using unregistered email"):

        login_page.login(invalid_email, invalid_password)

    with allure.step("Verify login is rejected"):

        expect(login_page.error_message()).to_be_visible()

        expect(login_page.login_heading()).to_be_visible()

        expect(login_page.logged_in_indicator()).not_to_be_visible()

        expect(logout_page.button_logout()).not_to_be_visible()
