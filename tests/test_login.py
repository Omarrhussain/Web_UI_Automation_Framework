import pytest
from core.assertions import AssertUtils
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_successful_login(driver, env_config, test_data):
    login_page = LoginPage(driver, timeout=env_config["timeout"])
    inventory_page = InventoryPage(driver, timeout=env_config["timeout"])

    login_page.open(env_config["base_url"])
    creds = test_data["standard_user"]
    login_page.login(creds["username"], creds["password"])

    AssertUtils.assert_equals(inventory_page.get_heading(), "Products", "Inventory Heading")
    AssertUtils.assert_equals(inventory_page.header.get_cart_count(), 0, "Initial Cart Count")


@pytest.mark.regression
@pytest.mark.parametrize(
    "username,password,expected_error",
    [
        ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),
        ("invalid_user", "wrong_pass", "Username and password do not match"),
        ("", "secret_sauce", "Username is required"),
    ],
)
def test_invalid_login_scenarios(driver, env_config, username, password, expected_error):
    login_page = LoginPage(driver, timeout=env_config["timeout"])
    login_page.open(env_config["base_url"])
    login_page.login(username, password)

    AssertUtils.assert_contains(expected_error, login_page.get_error_text(), "Login Validation")
