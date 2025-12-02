import allure
from pages.main_page import MainPage

@allure.feature("Навигация по меню")
@allure.severity(allure.severity_level.CRITICAL)
def test_navigation(browser_page):
    main = MainPage(browser_page)

    main.open_main_page()

    NAV_ITEMS = ["services", "about", "contacts"]

    for item in NAV_ITEMS:
        main.open_main_page()
        main.click_menu(item)
        assert item in browser_page.url.lower(), f"Ожидали URL содержащий '{item}'"
