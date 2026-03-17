from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage

class InventoryPage(BasePage):
    url = "https://www.saucedemo.com/inventory.html"

    logo = (By.CLASS_NAME, "app_logo")
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    cart_badge_state = (By.CSS_SELECTOR, "span[data-test='shopping-cart-badge']")
    sort_dropdown = (By.CLASS_NAME, "product_sort_container")
    item_prices = (By.CLASS_NAME, "inventory_item_price")

    def get_logo_text(self):
        return self.get_text(self.logo)

    def add_item_to_cart(self, item_name):
        locator = (
            By.XPATH,
            f"//div[text()='{item_name}']/ancestor::div[@class='inventory_item']//button",
        )
        self.click(locator)

    def cart_badge(self):
        return self.find(self.cart_badge_state).text

    def open_cart(self):
        self.click(self.cart_icon)

    def sort_by(self, visible_text):
        dropdown = self.find(self.sort_dropdown)
        Select(dropdown).select_by_visible_text(visible_text)

    def get_all_prices(self):
        elements = self.find_all(self.item_prices)
        return [float(el.text.replace("$", "")) for el in elements]
    