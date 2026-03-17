import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

USERNAME = "standard_user"
PASSWORD = "secret_sauce"

def test_login_positive(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.open_page()
    login_page.login(USERNAME, PASSWORD)

    assert inventory_page.get_logo_text() == "Swag Labs"

@pytest.mark.parametrize("username, password, error_text", [
    ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),
    ("problem_user", "", "Password is required"),
    ("", "", "Username is required"),
])
def test_login_negative(driver, username, password, error_text):
    page = LoginPage(driver)

    page.open_page()
    page.login(username, password)
    assert error_text in page.get_error_message()