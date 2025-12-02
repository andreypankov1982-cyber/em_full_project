import allure
from pages.main_page import MainPage

@allure.feature("UI Smoke Test")
@allure.severity(allure.severity_level.MINOR)
def test_ui_smoke(browser_page):
    main = MainPage(browser_page)

    main.open_main_page()

    assert browser_page.locator("header img").is_visible()

    assert browser_page.locator("h1").count() > 0

    main.check_console_errors()
