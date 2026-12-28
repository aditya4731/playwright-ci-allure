import os

import allure
import pytest

from pages.login_page import LoginPage

PASSWORD = "secret_sauce"


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """On a failed test call, save a full-page screenshot and attach it to Allure.

    Runs during the call phase, while the page is still open. Traces are
    handled by pytest-playwright (--tracing=retain-on-failure in pytest.ini).
    """
    outcome = yield
    rep = outcome.get_result()
    if rep.when != "call" or not rep.failed:
        return
    page = item.funcargs.get("page")
    if page is None or page.is_closed():
        return
    os.makedirs("screenshots", exist_ok=True)
    path = os.path.join("screenshots", item.name + ".png")
    try:
        page.screenshot(path=path, full_page=True)
        allure.attach.file(
            path, name="failure-screenshot", attachment_type=allure.attachment_type.PNG
        )
    except Exception as exc:  # never mask the real test failure
        print(f"failure screenshot not captured: {exc}")


@pytest.fixture
def login_page(page):
    return LoginPage(page).open()


@pytest.fixture
def logged_in(login_page, page):
    login_page.login("standard_user", PASSWORD)
    page.wait_for_url("**/inventory.html")
    return page
