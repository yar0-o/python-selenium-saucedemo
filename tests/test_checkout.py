from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPageOne, CheckoutPageTwo

USERNAME = "standard_user"
PASSWORD = "secret_sauce"


def test_checkout_flow(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_one = CheckoutPageOne(driver)
    checkout_two = CheckoutPageTwo(driver)

    # Login
    login_page.open_page()
    login_page.login(USERNAME, PASSWORD)

    # Add item
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.open_cart()

    # Checkout step 1
    cart_page.click_checkout()
    checkout_one.fill_form("John", "Doe", "12345")

    # Checkout step 2
    total_price = checkout_two.get_total_price()
    assert total_price > 0

    assert "SauceCard #" in checkout_two.get_payment_info()

    checkout_two.finish_checkout()

    assert checkout_two.get_success_message() == "Thank you for your order!"