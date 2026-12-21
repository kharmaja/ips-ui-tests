import re

import allure
from playwright.sync_api import Page, expect

from ips_ui_tests.enums import Section


class DashboardPage:
    """Действия и элементы страницы состояния помпы."""

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url.rstrip("/")
        self.pump_name = page.get_by_placeholder("например, student_ivanov")
        self.apply_pump = page.get_by_role("button", name="Применить")
        self.glucose_input = page.get_by_label("Значение глюкозы")
        self.send_glucose_button = page.get_by_role("button", name="Отправить")
        self.alerts_link = page.get_by_role("link", name=re.compile(Section.ALERTS))
        self.alerts_counter = self.alerts_link.locator("span").filter(
            has_text=re.compile(r"^\s*\d+\s*$")
        )
        display = page.get_by_role("region", name="Текущий уровень глюкозы")
        self.glucose_value = display.locator(".glucose-value")
        self.glucose_level = display.locator(".glucose-level-label")

    @allure.step("Открыть панель управления")
    def open(self):
        self.page.goto(f"{self.base_url}/dashboard")

    @allure.step("Выбрать помпу {pump_id}")
    def select_pump(self, pump_id: str):
        self.pump_name.fill(pump_id)
        self.apply_pump.click()
        expect(self.apply_pump).to_be_disabled()

    @allure.step("Отправить значение глюкозы {value}")
    def send_glucose(self, value: str):
        self.glucose_input.fill(value)
        self.send_glucose_button.click()
