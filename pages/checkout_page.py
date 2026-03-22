from playwright.sync_api import Page, expect


class CheckoutPage:

    def __init__(self, page: Page):
        self.page = page
        # Step 1 - form fields
        self.first_name = page.locator("[data-test='firstName']")
        self.last_name = page.locator("[data-test='lastName']")
        self.postal_code = page.locator("[data-test='postalCode']")
        self.continue_button = page.locator("[data-test='continue']")
        self.error_message = page.locator("[data-test='error']")
        # Step 2 - order overview
        self.finish_button = page.locator("[data-test='finish']")
        self.cart_items = page.locator(".cart_item")
        self.total_label = page.locator(".summary_total_label")
        # Order complete
        self.complete_header = page.locator(".complete-header")

    def fill_customer_info(self, first: str, last: str, postal: str):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)
        self.continue_button.click()

    def get_order_total(self) -> str:
        return self.total_label.inner_text()

    def finish_order(self):
        self.finish_button.click()

    def verify_order_complete(self):
        expect(self.complete_header).to_have_text("Thank you for your order!")

    def verify_checkout_error(self, text: str):
        expect(self.error_message).to_contain_text(text)