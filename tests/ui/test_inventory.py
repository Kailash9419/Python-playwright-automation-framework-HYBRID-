from playwright.sync_api import Page

from pages.inventory_page import InventoryPage


class TestInventory:

    def test_products_page_loads(self, logged_in: Page):
        """TC_INV_01: Products page should load with 6 items."""
        inv = InventoryPage(logged_in)
        inv.verify_on_inventory_page()
        names = inv.get_product_names()
        assert len(names) == 6, f"Expected 6 products, got {len(names)}"

    def test_add_single_product_to_cart(self, logged_in: Page):
        """TC_INV_02: Adding a product should update cart badge to 1."""
        inv = InventoryPage(logged_in)
        inv.add_product_to_cart("Sauce Labs Backpack")
        assert inv.get_cart_count() == 1

    def test_add_multiple_products_to_cart(self, logged_in: Page):
        """TC_INV_03: Cart badge should show 2 after adding 2 items."""
        inv = InventoryPage(logged_in)
        inv.add_product_to_cart("Sauce Labs Backpack")
        inv.add_product_to_cart("Sauce Labs Bike Light")
        assert inv.get_cart_count() == 2

    def test_remove_product_from_cart(self, logged_in: Page):
        """TC_INV_04: Removing product should reset cart count to 0."""
        inv = InventoryPage(logged_in)
        inv.add_product_to_cart("Sauce Labs Backpack")
        inv.remove_product_from_cart("Sauce Labs Backpack")
        assert inv.get_cart_count() == 0

    def test_sort_by_name_az(self, logged_in: Page):
        """TC_INV_05: Sort A-Z should return alphabetical order."""
        inv = InventoryPage(logged_in)
        inv.sort_products("az")
        names = inv.get_product_names()
        assert names == sorted(names)

    def test_sort_by_name_za(self, logged_in: Page):
        """TC_INV_06: Sort Z-A should return reverse alphabetical order."""
        inv = InventoryPage(logged_in)
        inv.sort_products("za")
        names = inv.get_product_names()
        assert names == sorted(names, reverse=True)

    def test_sort_by_price_low_to_high(self, logged_in: Page):
        """TC_INV_07: Prices should be ascending after sort."""
        inv = InventoryPage(logged_in)
        inv.sort_products("lohi")
        prices = inv.get_product_prices()
        assert prices == sorted(prices)

    def test_sort_by_price_high_to_low(self, logged_in: Page):
        """TC_INV_08: Prices should be descending after sort."""
        inv = InventoryPage(logged_in)
        inv.sort_products("hilo")
        prices = inv.get_product_prices()
        assert prices == sorted(prices, reverse=True)