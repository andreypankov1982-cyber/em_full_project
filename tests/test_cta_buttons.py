import allure
from pages.main_page import MainPage

@allure.feature("CTA-кнопки")
@allure.severity(allure.severity_level.NORMAL)
def test_cta_buttons(browser_page):
    main = MainPage(browser_page)

    main.open_main_page()

    CTAS = ["submit_request", "learn_more", "vacancies"]

    for btn in CTAS:
        main.open_main_page()
        main.click_cta(btn)
        assert browser_page.url != main.BASE_URL, "Переход не произошёл"
