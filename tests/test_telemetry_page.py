import re

import allure
import pytest
from playwright.sync_api import expect


SCENARIO_NAMES = [
    pytest.param("raising_scenario", id="raising"),
    pytest.param("low_high_scenario", id="low-high"),
]
INITIAL_GLUCOSE = "5.5"
TELEMETRY_UPDATE_TIMEOUT_MS = 60_000


@allure.epic("Симулятор помпы")
@allure.feature("Телеметрия")
class TestTelemetryPage:
    @allure.title("Обновление сохраняет непустой список сценариев телеметрии")
    def test_refresh_scenarios(self, telemetry_page):
        expect(telemetry_page.heading).to_be_visible()
        expect(telemetry_page.scenarios.first).to_be_visible()

        response = telemetry_page.refresh()

        assert response.ok, f"Не удалось обновить сценарии: HTTP {response.status}"
        expect(telemetry_page.scenarios.first).to_be_visible()

    @allure.title("Сценарий {name} можно запустить и остановить")
    @pytest.mark.parametrize("name", SCENARIO_NAMES)
    def test_start_and_stop_scenario(self, telemetry_page, name):
        scenario = telemetry_page.scenario(name)
        expect(scenario).to_be_visible()

        telemetry_page.start_scenario(name)
        expect(
            telemetry_page.stop_button(name),
            f"После запуска сценария {name} должна появиться кнопка остановки",
        ).to_be_visible()

        telemetry_page.stop_scenario(name)

        expect(telemetry_page.start_button(name)).to_be_visible()

    @allure.title("Сценарий {name} генерирует новое значение глюкозы")
    @pytest.mark.parametrize("name", SCENARIO_NAMES)
    def test_scenario_generates_glucose(self, dashboard, sidebar, telemetry_page, name):
        sidebar.open_section("Панель управления")
        dashboard.send_glucose(INITIAL_GLUCOSE)
        expect(dashboard.glucose_value).to_have_text(INITIAL_GLUCOSE)
        sidebar.open_section("Телеметрия")

        telemetry_page.start_scenario(name)
        expect(telemetry_page.stop_button(name)).to_be_visible()
        sidebar.open_section("Панель управления")

        expect(
            dashboard.glucose_value,
            f"Сценарий {name} должен изменить исходное значение глюкозы {INITIAL_GLUCOSE}",
        ).to_have_text(
            re.compile(rf"^(?!{re.escape(INITIAL_GLUCOSE)}$)\d+(?:\.\d+)?$"),
            timeout=TELEMETRY_UPDATE_TIMEOUT_MS,
        )
