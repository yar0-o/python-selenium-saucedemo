from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    username_input = (By.ID, 'user-name')
    password_input = (By.ID, 'password')
    login_button = (By.ID, 'login-button')
    error_message = (By.CSS_SELECTOR, "h3[data-test='error']")

    def open_page(self):
        self.open(self.URL)

    def login(self, username, password):
        self.type(self.username_input, username)
        self.type(self.password_input, password)
        self.click(self.login_button)

    def get_error_message(self):
        return self.get_text(self.error_message)