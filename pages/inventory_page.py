from selenium.webdriver.common.by import By
from core.base_page import BasePage
from pages.components.header import HeaderComponent


class InventoryPage(BasePage):
    _PAGE_TITLE = (By.CLASS_NAME, "title")

    def __init__(self, driver, timeout: int = 10):
        super().__init__(driver, timeout)
        self.header = HeaderComponent(driver, timeout)

    def get_heading(self) -> str:
        return self.get_text(self._PAGE_TITLE)
