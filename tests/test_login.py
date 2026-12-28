import allure
import pytest
from playwright.sync_api import expect

from conftest import PASSWORD


@allure.feature("Login")
@pytest.mark.smoke
def test_login_success(login_page, page):
    login_page.login("standard_user", PASSWORD)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator(".title")).to_have_text("Products")


@allure.feature("Login")
def test_login_wrong_password(login_page):
    login_page.login("standard_user", "wrong")
    expect(login_page.error).to_contain_text("do not match")


@allure.feature("Login")
def test_login_locked_out_user(login_page):
    login_page.login("locked_out_user", PASSWORD)
    expect(login_page.error).to_contain_text("locked out")


@allure.feature("Login")
def test_login_requires_username(login_page):
    login_page.login("", "")
    expect(login_page.error).to_contain_text("Username is required")
