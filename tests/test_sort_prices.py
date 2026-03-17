from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

USERNAME = "standard_user"
PASSWORD = "secret_sauce"

def test_sort_prices_low_to_high(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.open_page()
    login_page.login(USERNAME, PASSWORD)

    inventory_page.sort_by("Price (low to high)")

    actual_prices = inventory_page.get_all_prices()
    expected_prices = sorted(actual_prices)

    assert actual_prices == expected_prices, f"Prices are not sorted! Got {actual_prices}"