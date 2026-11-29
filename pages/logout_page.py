import re

from locators.automation_exercise_locator import locator


class LogoutPage:

    def __init__(self, page):
        self.page = page

    def button_logout(self):
        return self.page.locator(locator.button_logout)

    def click_button_logout(self):
        self.button_logout().click()

    def button_signup_login(self):
        return self.page.locator(locator.button_signup_login)

    def login_heading(self):
        return self.page.get_by_role(
            "heading",
            name=re.compile(f"^{re.escape(locator.login_heading)}$", re.IGNORECASE),
        )

    def logged_in_indicator(self):
        return self.page.locator(locator.logged_in_menu).filter(
            has_text=locator.user_name
        )

    def refresh_page(self):
        self.page.reload(wait_until="domcontentloaded")
