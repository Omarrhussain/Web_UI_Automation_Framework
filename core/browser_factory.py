from abc import ABC, abstractmethod
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


class ExecutionStrategy(ABC):
    @abstractmethod
    def create_driver(self, headless: bool, grid_url: str | None = None) -> webdriver.Remote:
        pass


class ChromeStrategy(ExecutionStrategy):
    def create_driver(self, headless: bool, grid_url: str | None = None) -> webdriver.Remote:
        options = ChromeOptions()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")

        if grid_url:
            return webdriver.Remote(command_executor=grid_url, options=options)
        return webdriver.Chrome(options=options)


class FirefoxStrategy(ExecutionStrategy):
    def create_driver(self, headless: bool, grid_url: str | None = None) -> webdriver.Remote:
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")

        if grid_url:
            return webdriver.Remote(command_executor=grid_url, options=options)
        return webdriver.Firefox(options=options)


class BrowserFactory:
    _STRATEGIES: dict[str, ExecutionStrategy] = {
        "chrome": ChromeStrategy(),
        "firefox": FirefoxStrategy(),
    }

    @classmethod
    def create_driver(
        cls, browser: str, headless: bool = False, grid_url: str | None = None
    ) -> webdriver.Remote:
        strategy = cls._STRATEGIES.get(browser.lower())
        if not strategy:
            supported = ", ".join(cls._STRATEGIES.keys())
            raise ValueError(f"Unsupported browser '{browser}'. Choose from: {supported}")

        driver = strategy.create_driver(headless=headless, grid_url=grid_url)
        if not headless:
            driver.maximize_window()
        return driver
