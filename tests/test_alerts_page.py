import allure
import pytest
from playwright.sync_api import expect

from ips_ui_tests.enums import Section
from ips_ui_tests.patterns import NON_WHITESPACE


@allure.epic("Симулятор помпы")
@allure.feature("Тревоги")
class TestAlertsPage:
    @allure.title("У новой помпы список тревог пуст")
    def test_new_pump_has_no_alerts(self, alerts_page, sidebar):
        sidebar.open_section(Section.ALERTS)

        expect(alerts_page.heading).to_be_visible()
        expect(alerts_page.empty_message).to_be_visible()

    @allure.title("Тревога при глюкозе {value} отображается на странице тревог")
    @pytest.mark.parametrize(
        "value",
        [
            pytest.param("4.4", id="low-glucose"),
            pytest.param("10.1", id="high-glucose"),
        ],
    )
    def test_alert_is_visible_in_list(self, dashboard, sidebar, alerts_page, value):
        dashboard.send_glucose(value)
        expect(dashboard.alerts_counter).to_have_text("1")

        sidebar.open_section(Section.ALERTS)
        expect(alerts_page.heading).to_be_visible()
        expect(alerts_page.empty_message).to_be_hidden()
        expect(alerts_page.body).to_contain_text(NON_WHITESPACE)
