import pytest

from utils.config import URL_PROD, DEFAULT_TIMEOUT, VIEWPORT


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):

    return {**browser_context_args, "viewport": VIEWPORT}


@pytest.fixture
def home_page(page):

    page.set_default_timeout(DEFAULT_TIMEOUT)

    page.goto(URL_PROD, wait_until="domcontentloaded")

    return page
