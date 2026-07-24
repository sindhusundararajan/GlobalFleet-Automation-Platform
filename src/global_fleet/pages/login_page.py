# from conftest import driver - Should nt import anything from conftest pag
# from conftest import ui_base_url
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver):
        self.driver = driver

        # Adding Locators
        self.USERNAME_FIELD = (By.ID, "user-name")
        self.PASSWORD_FIELD = (By.ID, "password")
        self.LOGIN_BUTTON = (By.ID, "login-button")
        self.ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
        self.PRODUCTS_TITLE = (By.CLASS_NAME, "title")

    def load(self, ui_base_url):
        self.driver.get(ui_base_url)

    def login(self, username, password):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located
            (self.USERNAME_FIELD)).send_keys(username)

        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located
            (self.PASSWORD_FIELD)).send_keys(password)

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable
            (self.LOGIN_BUTTON)).click()

    def get_error_message(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located
            (self.ERROR_MESSAGE)).text

    def is_login_successful(self):
        return WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element(self.PRODUCTS_TITLE, "Products"))


"""
So the first bug was locator mismatch, 
so I didn't copy paste the perfect ID. 
So I got error due to that. 
The second one was I passed self comma self dot driver in its login success. So that is an error. The third one would be case sensitive mismatch. because the products I gave was caps. And in the website, it was in camel case. 
So these are the errors as far as I remember.
"""
