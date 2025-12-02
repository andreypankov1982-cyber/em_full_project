import allure
from pages.base_page import BasePage

class MainPage(BasePage):

    BASE_URL = "https://www.effective-mobile.ru/"

    MENU = {
        "services": "header a[href='/services']",
        "about": "header a[href='/about']",
        "contacts": "header a[href='/contacts']",
    }

    CTA_BUTTONS = {
        "submit_request": "//a[contains(text(),'Оставить заявку')]",
        "learn_more": "//a[contains(text(),'Узнать больше')]",
        "vacancies": "//a[contains(text(),'Актуальные вакансии')]",
    }

    @allure.step("Открываем главную страницу сайта")
    def open_main_page(self):
        self.open_url(self.BASE_URL)

    @allure.step("Переходим по пункту меню: {menu}")
    def click_menu(self, menu: str):
        locator = self.MENU[menu]
        self.click(locator)

    @allure.step("Нажимаем кнопку: {name}")
    def click_cta(self, name: str):
        locator = self.CTA_BUTTONS[name]
        self.click(locator)
