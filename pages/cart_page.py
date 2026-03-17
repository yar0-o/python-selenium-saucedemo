from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class CartPage(BasePage):
    URL = "https://www.saucedemo.com/cart.html"
    checkout_button = (By.ID, "checkout")

    def open_page(self):
        self.open(self.URL)

    def click_checkout(self):
        self.click(self.checkout_button)