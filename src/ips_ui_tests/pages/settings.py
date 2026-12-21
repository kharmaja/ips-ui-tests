import allure
from playwright.sync_api import Page


class SettingsPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", name="Пороги глюкозы")
        self.basal_limit = page.get_by_label("Лимит базальной скорости")
        self.save_button = page.get_by_role("button", name="Сохранить")
        self.cancel_button = page.get_by_role("button", name="Отмена")

    @allure.step("Изменить лимит базальной скорости на {value}%")
    def fill_basal_limit(self, value: str):
        self.basal_limit.fill(value)

    @allure.step("Сохранить настройки")
    def save(self):
        self.save_button.click()
        self.page.wait_for_load_state("networkidle")

    @allure.step("Отменить изменения настроек")
    def cancel(self):
        self.cancel_button.click()
