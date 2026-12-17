import re

import allure
import pytest
from playwright.sync_api import expect


@allure.epic("Симулятор помпы")
@allure.feature("Навигация")
class TestNavigation:
    @allure.title("Из панели управления открывается раздел «{section}»")
    @pytest.mark.parametrize(
        ("section", "path", "heading"),
        [
            pytest.param("Телеметрия", "telemetry", "Сценарии телеметрии", id="telemetry"),
            pytest.param("Тревоги", "alerts", "Активные тревоги", id="alerts"),
            pytest.param("Настройки", "settings", "Пороги глюкозы", id="settings"),
        ],
    )
    def test_open_section(self, sidebar, page, section, path, heading):
        sidebar.open_section(section)

        expect(page).to_have_url(re.compile(rf"/{path}/?(?:\?.*)?$"))
        expect(sidebar.link(section)).to_have_attribute("aria-current", "page")
        expect(sidebar.heading(heading)).to_be_visible()

    @allure.title("Из настроек можно вернуться на панель управления")
    def test_return_to_dashboard(self, sidebar, dashboard):
        sidebar.open_section("Настройки")

        sidebar.open_section("Панель управления")

        expect(dashboard.glucose_value).to_be_visible()
        expect(sidebar.link("Панель управления")).to_have_attribute("aria-current", "page")
