import re

import allure
import pytest

from playwright.sync_api import expect

from pages.logout_page import LogoutPage

from utils.config import URL_PROD

pytestmark = [pytest.mark.logout, pytest.mark.regression]


# ==========================
# REUSABLE ASSERTION
# ==========================


def assert_guest_state(logout_page):

    expect(logout_page.button_signup_login()).to_be_visible()

    expect(logout_page.logged_in_indicator()).not_to_be_visible()

    expect(logout_page.button_logout()).not_to_be_visible()


# ==========================
# POSITIVE LOGOUT TEST
# ==========================


@pytest.mark.smoke
@pytest.mark.positive
@allure.feature("Logout")
@allure.story("Positive Logout Testing")
@allure.title("TC-LOGOUT-001 - Successful logout")
@allure.severity(allure.severity_level.CRITICAL)
def test_logout(login):

    logout_page = LogoutPage(login)

    with allure.step("Verify user is logged in"):

        expect(logout_page.logged_in_indicator()).to_be_visible()

    with allure.step("Click logout button"):

        logout_page.click_button_logout()

    with allure.step("Verify login page is displayed"):

        expect(login).to_have_url(re.compile(r"/login/?$"))

        expect(logout_page.login_heading()).to_be_visible()

    with allure.step("Verify user is logged out"):

        assert_guest_state(logout_page)


# ==========================
# NEGATIVE LOGOUT TEST 01
# ==========================


@pytest.mark.negative
@allure.feature("Logout")
@allure.story("Negative Logout Testing")
@allure.title("TC-LOGOUT-002 - Session remains invalid after logout")
@allure.severity(allure.severity_level.CRITICAL)
def test_session_invalid_after_logout(login):

    logout_page = LogoutPage(login)

    with allure.step("Verify authenticated session"):

        expect(logout_page.logged_in_indicator()).to_be_visible()

    with allure.step("Logout from account"):

        logout_page.click_button_logout()

        expect(logout_page.login_heading()).to_be_visible()

        assert_guest_state(logout_page)

    with allure.step("Reopen home page after logout"):

        login.goto(URL_PROD, wait_until="domcontentloaded")

        assert_guest_state(logout_page)

    with allure.step("Refresh page after logout"):

        logout_page.refresh_page()

    with allure.step("Verify session is not restored"):

        assert_guest_state(logout_page)


# ==========================
# NEGATIVE LOGOUT TEST 02
# ==========================


@pytest.mark.negative
@allure.feature("Logout")
@allure.story("Negative Logout Testing")
@allure.title("TC-LOGOUT-003 - Logout unavailable for guest user")
@allure.severity(allure.severity_level.NORMAL)
def test_logout_unavailable_for_guest(home_page):

    logout_page = LogoutPage(home_page)

    with allure.step("Open website as guest user"):

        expect(logout_page.button_signup_login()).to_be_visible()

    with allure.step("Verify guest cannot access logout menu"):

        assert_guest_state(logout_page)
