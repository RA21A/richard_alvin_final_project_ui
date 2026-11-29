import allure
import pytest

from playwright.sync_api import expect

from pages.products_page import ProductsPage

from data.automation_exercise_data import SEARCH_DATA

pytestmark = [pytest.mark.search, pytest.mark.regression]


# ==========================
# POSITIVE SEARCH TEST
# ==========================


@pytest.mark.smoke
@pytest.mark.positive
@allure.feature("Search")
@allure.story("Positive Search Testing")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize(
    "test_data",
    SEARCH_DATA["valid_products"],
    ids=[item["test_id"] for item in SEARCH_DATA["valid_products"]],
)
def test_search_existing_product(home_page, test_data):

    allure.dynamic.title(f"{test_data['test_id']} - " f"Search {test_data['keyword']}")

    products_page = ProductsPage(home_page)

    keyword = test_data["keyword"]

    expected_product = test_data["expected_product"]

    with allure.step("Open products page"):

        products_page.click_button_products()

        expect(products_page.all_products_heading()).to_be_visible()

    with allure.step(f"Search product: {keyword}"):

        products_page.search_product(keyword)

    with allure.step("Verify searched products page"):

        expect(products_page.searched_products_heading()).to_be_visible()

    with allure.step("Verify expected product"):

        expect(products_page.matching_product(expected_product)).to_be_visible()

    with allure.step("Verify search results relevance"):

        product_names = products_page.get_product_names()

        assert product_names, "Search results must not be empty"

        assert all(keyword.casefold() in name.casefold() for name in product_names), (
            f"Unrelated products found: " f"{product_names}"
        )


# ==========================
# NEGATIVE SEARCH TEST
# ==========================


@pytest.mark.negative
@allure.feature("Search")
@allure.story("Negative Search Testing")
@allure.title("TC-SEARCH-003 - Search non-existing product")
@allure.severity(allure.severity_level.NORMAL)
def test_search_non_existing_product(home_page):

    products_page = ProductsPage(home_page)

    keyword = SEARCH_DATA["invalid_product"]["keyword"]

    with allure.step("Open products page"):

        products_page.click_button_products()

        expect(products_page.all_products_heading()).to_be_visible()

    with allure.step("Verify catalogue is not empty"):

        expect(products_page.product_cards().first).to_be_visible()

    with allure.step(f"Search invalid keyword: {keyword}"):

        products_page.search_product(keyword)

    with allure.step("Verify searched products page"):

        expect(products_page.searched_products_heading()).to_be_visible()

    with allure.step("Verify no product is returned"):

        expect(products_page.product_cards()).to_have_count(0)
