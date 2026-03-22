from playwright.sync_api import Page

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class TestCheckout:

    def test_complete_checkout_flow(self, logged_in_with_item: Page):
        """TC_CHK_01: Full E2E — add item, checkout, complete order."""
        inv = InventoryPage(logged_in_with_item)
        inv.go_to_cart()

        cart = CartPage(logged_in_with_item)
        cart.verify_item_in_cart("Sauce Labs Backpack")
        cart.proceed_to_checkout()

        checkout = CheckoutPage(logged_in_with_item)
        checkout.fill_customer_info("Rahul", "Sharma", "110001")
        checkout.finish_order()
        checkout.verify_order_complete()

    def test_cart_shows_added_item(self, logged_in_with_item: Page):
        """TC_CHK_02: Cart should display the added item."""
        inv = InventoryPage(logged_in_with_item)
        inv.go_to_cart()

        cart = CartPage(logged_in_with_item)
        cart.verify_item_in_cart("Sauce Labs Backpack")
        assert cart.get_cart_item_count() == 1

    def test_remove_item_from_cart(self, logged_in_with_item: Page):
        """TC_CHK_03: Removing item from cart should empty it."""
        inv = InventoryPage(logged_in_with_item)
        inv.go_to_cart()

        cart = CartPage(logged_in_with_item)
        cart.remove_item("Sauce Labs Backpack")
        cart.verify_cart_is_empty()

    def test_checkout_requires_first_name(self, logged_in_with_item: Page):
        """TC_CHK_04: Missing first name should show error."""
        InventoryPage(logged_in_with_item).go_to_cart()
        CartPage(logged_in_with_item).proceed_to_checkout()

        checkout = CheckoutPage(logged_in_with_item)
        checkout.fill_customer_info("", "Sharma", "110001")
        checkout.verify_checkout_error("First Name is required")

    def test_checkout_requires_last_name(self, logged_in_with_item: Page):
        """TC_CHK_05: Missing last name should show error."""
        InventoryPage(logged_in_with_item).go_to_cart()
        CartPage(logged_in_with_item).proceed_to_checkout()

        checkout = CheckoutPage(logged_in_with_item)
        checkout.fill_customer_info("Rahul", "", "110001")
        checkout.verify_checkout_error("Last Name is required")

    def test_checkout_requires_postal_code(self, logged_in_with_item: Page):
        """TC_CHK_06: Missing postal code should show error."""
        InventoryPage(logged_in_with_item).go_to_cart()
        CartPage(logged_in_with_item).proceed_to_checkout()

        checkout = CheckoutPage(logged_in_with_item)
        checkout.fill_customer_info("Rahul", "Sharma", "")
        checkout.verify_checkout_error("Postal Code is required")