import re

from locators.automation_exercise_locator import locator


class ProductsPage:

    def __init__(self, page):
        self.page = page

    def click_button_products(self):
        self.page.locator(locator.button_products).click()

    def all_products_heading(self):
        return self.page.get_by_role(
            "heading",
            name=re.compile(
                f"^{re.escape(locator.all_products_heading)}$", re.IGNORECASE
            ),
        )

    def fill_search_product(self, keyword):
        self.page.locator(locator.input_search).fill(keyword)

    def click_button_search(self):
        self.page.locator(locator.button_search).click()

    def search_product(self, keyword):
        self.fill_search_product(keyword)
        self.click_button_search()

    def searched_products_heading(self):
        return self.page.get_by_role(
            "heading",
            name=re.compile(
                f"^{re.escape(locator.searched_products_heading)}$", re.IGNORECASE
            ),
        )

    def product_cards(self):
        return self.page.locator(locator.product_cards)

    def product_names(self):
        return self.page.locator(locator.product_names)

    def matching_product(self, product_name):
        return self.product_names().and_(
            self.page.get_by_text(product_name, exact=True)
        )

    def get_product_names(self):
        return [
            " ".join(name.split()) for name in self.product_names().all_text_contents()
        ]
