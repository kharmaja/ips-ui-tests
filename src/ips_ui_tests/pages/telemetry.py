import allure
from playwright.sync_api import Page, expect


class TelemetryPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", name="Сценарии телеметрии")
        self.scenarios = page.locator(".scenario-item")
        self.refresh_button = page.get_by_role("button", name="Обновить")
        self.start_attempted = False
        self.stopped = False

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
        with self.page.expect_response(
            lambda response: response.request.method == "GET"
            and "/api/v1/pumps/" in response.url
            and response.url.endswith("/scenarios")
        ) as response_info:
            self.refresh_button.click()
        return response_info.value

    @allure.step("Запустить сценарий телеметрии {name}")
    def start_scenario(self, name: str):
        self.start_attempted = True
        self.start_button(name).click()

    @allure.step("Остановить сценарий телеметрии {name}")
    def stop_scenario(self, name: str):
        self.stop_button(name).click()
        expect(self.start_button(name)).to_be_visible()
        self.stopped = True
