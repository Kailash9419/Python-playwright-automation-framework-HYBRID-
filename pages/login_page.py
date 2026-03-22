from playwright.sync_api import Page, expect


class LoginPage:

    URL = "/"

    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator("[data-test='error']")

    def goto(self):
        self.page.goto(self.URL)

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def verify_login_success(self):
        expect(self.page).to_have_url("/inventory.html")

    def verify_error_shown(self, expected_text: str = None):
        expect(self.error_message).to_be_visible()
        if expected_text:
            expect(self.error_message).to_contain_text(expected_text)