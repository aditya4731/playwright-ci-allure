import allure
from playwright.sync_api import expect


@allure.feature("Cart")
def test_add_item_updates_badge(logged_in):
    logged_in.click('[data-test="add-to-cart-sauce-labs-backpack"]')
    expect(logged_in.locator(".shopping_cart_badge")).to_have_text("1")


@allure.feature("Cart")
def test_cart_contains_added_item(logged_in):
    logged_in.click('[data-test="add-to-cart-sauce-labs-backpack"]')
    logged_in.click(".shopping_cart_link")
    logged_in.wait_for_url("**/cart.html")
    expect(logged_in.locator(".cart_item .inventory_item_name")).to_have_text("Sauce Labs Backpack")


@allure.feature("Checkout")
def test_checkout_happy_path(logged_in):
    logged_in.click('[data-test="add-to-cart-sauce-labs-bike-light"]')
    logged_in.click(".shopping_cart_link")
    logged_in.click('[data-test="checkout"]')
    logged_in.fill('[data-test="firstName"]', "Test")
    logged_in.fill('[data-test="lastName"]', "User")
    logged_in.fill('[data-test="postalCode"]', "12345")
    logged_in.click('[data-test="continue"]')
    logged_in.click('[data-test="finish"]')
    expect(logged_in.locator(".complete-header")).to_have_text("Thank you for your order!")
