import allure
import pytest
from playwright.sync_api import expect

from ips_ui_tests.enums import Section
from ips_ui_tests.patterns import section_url


@allure.epic("Симулятор помпы")
@allure.feature("Навигация")
class TestNavigation:
    @allure.title("Из панели управления открывается раздел «{section}»")
    @pytest.mark.parametrize(
        ("section", "path", "heading"),
        [
            pytest.param(Section.TELEMETRY, "telemetry", "Сценарии телеметрии", id="telemetry"),
            pytest.param(Section.ALERTS, "alerts", "Активные тревоги", id="alerts"),
            pytest.param(Section.SETTINGS, "settings", "Пороги глюкозы", id="settings"),
        ],
    )
    def test_open_section(self, sidebar, page, section, path, heading):
        sidebar.open_section(section)

        expect(page).to_have_url(section_url(path))
        expect(sidebar.link(section)).to_have_attribute("aria-current", "page")
        expect(sidebar.heading(heading)).to_be_visible()

    @allure.title("Из настроек можно вернуться на панель управления")
    def test_return_to_dashboard(self, sidebar, dashboard):
        sidebar.open_section(Section.SETTINGS)

        sidebar.open_section(Section.DASHBOARD)

        expect(dashboard.glucose_value).to_be_visible()
        expect(sidebar.link(Section.DASHBOARD)).to_have_attribute("aria-current", "page")
