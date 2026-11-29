import warnings

import allure
import pytest

from playwright.sync_api import Error

from fixtures.browser import browser_context_args, home_page

from fixtures.login import account, login


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    report = outcome.get_result()

    if report.when in ("setup", "call") and report.failed:

        page = item.funcargs.get("page")

        if page is not None and not page.is_closed():

            try:

                allure.attach(
                    page.screenshot(timeout=5000),
                    name=f"Failure - {report.when}",
                    attachment_type=(allure.attachment_type.PNG),
                )

            except Error as error:

                warnings.warn(f"Screenshot failed: {error}")
