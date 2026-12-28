import allure
from playwright.sync_api import expect


@allure.feature("Inventory")
def test_inventory_lists_six_products(logged_in):
    expect(logged_in.locator(".inventory_item")).to_have_count(6)


@allure.feature("Inventory")
def test_sort_price_low_to_high(logged_in):
    logged_in.locator('[data-test="product-sort-container"]').select_option("lohi")
    prices = [
        float(t.replace("$", ""))
        for t in logged_in.locator(".inventory_item_price").all_inner_texts()
    ]
    assert prices == sorted(prices)


@allure.feature("Inventory")
def test_logout(logged_in):
    logged_in.click("#react-burger-menu-btn")
    logged_in.click("#logout_sidebar_link")
    expect(logged_in.locator('[data-test="login-button"]')).to_be_visible()
