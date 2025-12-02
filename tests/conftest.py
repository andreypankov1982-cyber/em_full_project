import pytest
from playwright.sync_api import sync_playwright
import allure

@pytest.fixture(scope="function")
def browser_page():

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080}
        )
        page = context.new_page()

        yield page

        if page.is_closed() is False:
            allure.attach(
                page.screenshot(full_page=True),
                name="final_screenshot",
                attachment_type=allure.attachment_type.PNG
            )
        browser.close()
