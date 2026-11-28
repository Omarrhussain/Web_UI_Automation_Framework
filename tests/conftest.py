import json
from pathlib import Path
import pytest
import pytest_html
from config.settings import load_config
from core.browser_factory import BrowserFactory


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="chrome or firefox")
    parser.addoption("--env", action="store", default="staging", help="dev, staging, or prod")
    parser.addoption("--headless", action="store_true", default=False, help="Run headless")
    parser.addoption("--grid-url", action="store", default=None, help="Optional Selenium Grid URL")


@pytest.fixture(scope="session")
def env_config(request) -> dict:
    env = request.config.getoption("--env")
    return load_config(env)


@pytest.fixture(scope="session")
def test_data() -> dict:
    data_file = Path(__file__).parent.parent / "test_data" / "users.json"
    with open(data_file, "r", encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    grid_url = request.config.getoption("--grid-url")

    web_driver = BrowserFactory.create_driver(
        browser=browser, headless=headless, grid_url=grid_url
    )
    yield web_driver
    web_driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extras = getattr(report, "extras", [])

    if report.when == "call" and report.failed:
        web_driver = item.funcargs.get("driver")
        if web_driver:
            screenshots_dir = Path("reports/screenshots")
            screenshots_dir.mkdir(parents=True, exist_ok=True)
            safe_name = item.name.replace("[", "_").replace("]", "_")
            screenshot_path = screenshots_dir / f"{safe_name}.png"
            web_driver.save_screenshot(str(screenshot_path))
            extras.append(pytest_html.extras.image(str(screenshot_path)))
            report.extras = extras
