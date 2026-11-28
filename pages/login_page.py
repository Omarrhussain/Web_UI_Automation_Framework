from selenium.webdriver.common.by import By
from core.base_page import BasePage


class LoginPage(BasePage):
    _USERNAME_INPUT = (By.ID, "user-name")
    _PASSWORD_INPUT = (By.ID, "password")
    _LOGIN_BTN = (By.ID, "login-button")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def login(self, username: str, password: str) -> None:
        self.type_text(self._USERNAME_INPUT, username)
        self.type_text(self._PASSWORD_INPUT, password, mask_log=True)
        self.click(self._LOGIN_BTN)

    def get_error_text(self) -> str:
        return self.get_text(self._ERROR_MESSAGE)
