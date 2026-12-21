import allure
from playwright.sync_api import Page, expect


class TelemetryPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", name="Сценарии телеметрии")
        self.scenarios = page.locator(".scenario-item")
        self.refresh_button = page.get_by_role("button", name="Обновить")

    def first_scenario(self):
        return self.scenarios.first

    def scenario(self, name: str):
        return self.scenarios.filter(has=self.page.get_by_text(name, exact=True))

    def start_button(self, name: str):
        return self.scenario(name).get_by_role("button", name="Запустить сценарий")

    def stop_button(self, name: str):
        return self.scenario(name).locator(".scenario-control-btn-stop")

    @allure.step("Обновить список сценариев")
    def refresh(self):
        self.refresh_button.click()
        self.page.wait_for_load_state("networkidle")

    @allure.step("Запустить сценарий телеметрии {name}")
    def start_scenario(self, name: str):
        self.start_button(name).click()

    @allure.step("Остановить сценарий телеметрии {name}")
    def stop_scenario(self, name: str):
        self.stop_button(name).click()
        expect(self.start_button(name)).to_be_visible()
