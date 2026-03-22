from playwright.sync_api import Page, expect


class CartPage:

    URL = "/cart.html"

    def __init__(self, page: Page):
        self.page = page
        self.cart_items = page.locator(".cart_item")
        self.checkout_button = page.locator("[data-test='checkout']")
        self.continue_shopping_button = page.locator("[data-test='continue-shopping']")
        self.page_title = page.locator(".title")

    def get_cart_item_names(self) -> list:
        return self.cart_items.locator(".inventory_item_name").all_inner_texts()

    def get_cart_item_count(self) -> int:
        return self.cart_items.count()

    def remove_item(self, item_name: str):
        item = self.cart_items.filter(has_text=item_name)
        item.get_by_role("button", name="Remove").click()

    def proceed_to_checkout(self):
        self.checkout_button.click()

    def verify_item_in_cart(self, item_name: str):
        item = self.cart_items.filter(has_text=item_name)
        expect(item).to_be_visible()

    def verify_cart_is_empty(self):
        expect(self.cart_items).to_have_count(0)