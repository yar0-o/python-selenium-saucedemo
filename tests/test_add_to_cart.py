from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

USERNAME = "standard_user"
PASSWORD = "secret_sauce"

def test_add_to_cart(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.open_page()
    login_page.login(USERNAME, PASSWORD)

    inventory_page.add_item_to_cart("Sauce Labs Backpack")

    assert inventory_page.cart_badge() == "1"