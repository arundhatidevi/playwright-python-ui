from pages.base_page import BasePage
from locators.login_locators import LoginLocators

class LoginPage(BasePage):

    URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

    def load(self):
        self.open(self.URL)

    def enter_username(self, username):
        self.fill(LoginLocators.USERNAME, username)

    def enter_password(self, password):
        self.fill(LoginLocators.PASSWORD, password)

    def click_login(self):
        self.click(LoginLocators.LOGIN_BTN)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def is_dashboard_visible(self):
        self.wait(LoginLocators.DASHBOARD)
