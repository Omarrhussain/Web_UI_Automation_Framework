from selenium.webdriver.common.by import By
from core.base_page import BasePage


class HeaderComponent(BasePage):
    _BURGER_MENU_BTN = (By.ID, "react-burger-menu-btn")
    _LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def get_cart_count(self) -> int:
        if self.is_visible(self._CART_BADGE, timeout=2):
            return int(self.get_text(self._CART_BADGE))
        return 0

    def logout(self) -> None:
        self.click(self._BURGER_MENU_BTN)
        self.click(self._LOGOUT_LINK)
