import pytest
import allure
from playwright.sync_api import Page

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import SAUCE_VALID_USER, SAUCE_PASSWORD, SAUCE_BASE_URL


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    page.goto(SAUCE_BASE_URL)
    return LoginPage(page)


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    return InventoryPage(page)


@pytest.fixture
def cart_page(page: Page):
    from pages.cart_page import CartPage
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page):
    from pages.checkout_page import CheckoutPage
    return CheckoutPage(page)


@pytest.fixture
def logged_in(page: Page) -> Page:
    page.goto(SAUCE_BASE_URL)
    lp = LoginPage(page)
    lp.login(SAUCE_VALID_USER, SAUCE_PASSWORD)
    page.wait_for_url("**/inventory.html")
    yield page


@pytest.fixture
def logged_in_with_item(logged_in: Page) -> Page:
    inv = InventoryPage(logged_in)
    inv.add_product_to_cart("Sauce Labs Backpack")
    yield logged_in

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            allure.attach(
                page.screenshot(full_page=True),
                name="Screenshot on Failure",
                attachment_type=allure.attachment_type.PNG
            )