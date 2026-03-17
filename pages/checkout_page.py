from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class CheckoutPageOne(BasePage):
    url = "https://www.saucedemo.com/checkout-step-one.html"

    firstname_input = (By.ID, "first-name")
    lastname_input = (By.ID, "last-name")
    postal_code_input = (By.ID, "postal-code")
    continue_button = (By.ID, "continue")

    def fill_form(self, firstname, lastname, postal_code):
        self.type(self.firstname_input, firstname)
        self.type(self.lastname_input, lastname)
        self.type(self.postal_code_input, postal_code)
        self.click(self.continue_button)

class CheckoutPageTwo(BasePage):
    finish_button = (By.ID, "finish")
    complete_header = (By.CSS_SELECTOR, "[data-test='complete-header']")
    payment_info = (By.CSS_SELECTOR, "[data-test='payment-info-value']")
    total_price = (By.CSS_SELECTOR, "[data-test='total-label']")

    def get_total_price(self):
        text = self.get_text(self.total_price)
        return float(text.replace("Total: $", ""))

    def get_payment_info(self):
        return self.get_text(self.payment_info)

    def finish_checkout(self):
        self.click(self.finish_button)

    def get_success_message(self):
        return self.get_text(self.complete_header)