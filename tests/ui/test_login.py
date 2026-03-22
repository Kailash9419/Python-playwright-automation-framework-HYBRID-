import pytest
import allure
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import SAUCE_VALID_USER, SAUCE_LOCKED_USER, SAUCE_PASSWORD

@allure.feature("Login")
class TestLogin:

    
    @allure.story("Valid Login")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_valid_login(self, login_page: LoginPage):
        """TC_LOGIN_01: Valid user should login successfully."""
        
        with allure.step("Valid credentials enter karo"):
            login_page.login(SAUCE_VALID_USER, SAUCE_PASSWORD)
        
        with allure.step("Dashboard pe redirect verify karo"):
            login_page.verify_login_success()

    @allure.story("Locked User Login")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_locked_user_cannot_login(self, login_page: LoginPage):
        """TC_LOGIN_02: Locked out user should see error message."""
        with allure.step("Locked user credentials enter karo"):
            login_page.login(SAUCE_LOCKED_USER, SAUCE_PASSWORD)
        with allure.step("Error message verify karo"):
            login_page.verify_error_shown("Sorry, this user has been locked out")

    @allure.story("Wrong Password")
    @allure.severity(allure.severity_level.NORMAL)
    def test_wrong_password_shows_error(self, login_page: LoginPage):
        """TC_LOGIN_03: Wrong password should show error."""
        with allure.step("Wrong password enter karo"):
            login_page.login(SAUCE_VALID_USER, "wrong_password")
        with allure.step("Error message verify karo"):
            login_page.verify_error_shown("Username and password do not match")

    @allure.story("Empty Username")
    @allure.severity(allure.severity_level.NORMAL)
    def test_empty_username_shows_error(self, login_page: LoginPage):
        """TC_LOGIN_04: Empty username should show error."""
        with allure.step("Username empty rakh ke login karo"):
            login_page.login("", SAUCE_PASSWORD)
        with allure.step("Validation error verify karo"):
            login_page.verify_error_shown("Username is required")

    @allure.story("Empty Password")
    @allure.severity(allure.severity_level.NORMAL)
    def test_empty_password_shows_error(self, login_page: LoginPage):
        """TC_LOGIN_05: Empty password should show error."""
        with allure.step("Password empty rakh ke login karo"):
            login_page.login(SAUCE_VALID_USER, "")
        with allure.step("Validation error verify karo"):
            login_page.verify_error_shown("Password is required")

    @allure.story("Logout")
    @allure.severity(allure.severity_level.MINOR)
    def test_logout_redirects_to_login(self, logged_in: Page):
        """TC_LOGIN_06: User should logout successfully."""
        with allure.step("Burger menu se logout karo"):
            inventory = InventoryPage(logged_in)
            inventory.logout()
        with allure.step("Login page pe redirect verify karo"):
            expect(logged_in).to_have_url("/")