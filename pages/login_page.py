import re

from locators.automation_exercise_locator import locator
from data.automation_exercise_data import LOGIN_DATA


class LoginPage:

    def __init__(self, page):
        self.page = page

    def click_button_signup_login(self):
        self.page.locator(locator.button_signup_login).click()

    def login_heading(self):
        return self.page.get_by_role(
            "heading",
            name=re.compile(f"^{re.escape(locator.login_heading)}$", re.IGNORECASE),
        )

    def fill_email(self, email):
        self.page.locator(locator.input_email).fill(email)

    def fill_password(self, password):
        self.page.locator(locator.input_password).fill(password)

    def click_button_login(self):
        self.page.locator(locator.button_login).click()

    def login(self, email, password):
        self.fill_email(email)
        self.fill_password(password)
        self.click_button_login()

    def logged_in_indicator(self):
        return self.page.locator(locator.logged_in_menu).filter(
            has_text=locator.user_name
        )

    def validate_name(self, name):
        return self.logged_in_indicator().get_by_text(name, exact=True)

    def error_message(self):
        return self.page.get_by_text(LOGIN_DATA["error_message"], exact=True)
