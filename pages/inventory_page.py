from playwright.sync_api import Page, expect


class InventoryPage:

    URL = "/inventory.html"

    def __init__(self, page: Page):
        self.page = page
        self.page_title = page.locator(".title")
        self.product_items = page.locator(".inventory_item")
        self.sort_dropdown = page.locator("[data-test='product-sort-container']")
        self.cart_icon = page.locator(".shopping_cart_link")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.burger_menu = page.locator("#react-burger-menu-btn")
        self.logout_link = page.locator("#logout_sidebar_link")

    def get_product_names(self) -> list:
        return self.product_items.locator(".inventory_item_name").all_inner_texts()

    def get_product_prices(self) -> list:
        prices = self.product_items.locator(".inventory_item_price").all_inner_texts()
        return [float(p.replace("$", "")) for p in prices]

    def add_product_to_cart(self, product_name: str):
        product = self.product_items.filter(has_text=product_name)
        product.get_by_role("button", name="Add to cart").click()

    def remove_product_from_cart(self, product_name: str):
        product = self.product_items.filter(has_text=product_name)
        product.get_by_role("button", name="Remove").click()

    def get_cart_count(self) -> int:
        if self.cart_badge.is_visible():
            return int(self.cart_badge.inner_text())
        return 0

    def sort_products(self, option: str):
        self.sort_dropdown.select_option(option)

    def go_to_cart(self):
        self.cart_icon.click()

    def logout(self):
        self.burger_menu.click()
        self.page.wait_for_selector("#logout_sidebar_link", state="visible")
        self.logout_link.click()

    def verify_on_inventory_page(self):
        expect(self.page).to_have_url("/inventory.html")
        expect(self.page_title).to_have_text("Products")