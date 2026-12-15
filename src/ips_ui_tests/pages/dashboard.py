from playwright.sync_api import Page


class DashboardPage:
    """Действия и элементы страницы состояния помпы."""

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url.rstrip("/")
        self.pump_name = page.get_by_placeholder("например, student_ivanov")
        self.apply_pump = page.get_by_role("button", name="Применить")
        self.glucose_input = page.get_by_label("Значение глюкозы")
        self.send_glucose_button = page.get_by_role("button", name="Отправить")
        display = page.get_by_role("region", name="Текущий уровень глюкозы")
        self.glucose_value = display.locator(".glucose-value")
        self.glucose_level = display.locator(".glucose-level-label")

    def open(self):
        self.page.goto(f"{self.base_url}/dashboard")

    def select_pump(self, pump_id: str):
        self.pump_name.fill(pump_id)
        self.apply_pump.click()

    def send_glucose(self, value: str):
        self.glucose_input.fill(value)
        self.send_glucose_button.click()
