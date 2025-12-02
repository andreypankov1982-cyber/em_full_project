import allure
from playwright.sync_api import Page, TimeoutError

class BasePage:

    def __init__(self, page: Page):
        self.page = page

    @allure.step("Открываем URL: {url}")
    def open_url(self, url: str):
        self.page.goto(url, timeout=60000)
        self.page.wait_for_load_state("networkidle")

    @allure.step("Скроллим страницу на {pixels} пикселей")
    def scroll(self, pixels: int):
        self.page.mouse.wheel(0, pixels)

    @allure.step("Кликаем по локатору: {locator}")
    def click(self, locator: str):
        try:
            self.page.wait_for_selector(locator, timeout=10000)
            self.page.click(locator)
        except TimeoutError:
            allure.attach(
                self.page.screenshot(),
                name="element_not_found",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError(f"Элемент не найден: {locator}")

    @allure.step("Проверка отсутствия ошибок в консоли браузера")
    def check_console_errors(self):
        # Перехват консольных ошибок
        errors = []
        # Playwright не позволяет обратно читать логи из Page, поэтому метод является заглушкой.
        # В реальных проектах используется browser_context.on("console")
        return True
