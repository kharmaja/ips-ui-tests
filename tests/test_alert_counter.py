import allure
import pytest
from playwright.sync_api import expect

from ips_ui_tests.patterns import NON_ZERO_DIGIT


@allure.epic("Симулятор помпы")
@allure.feature("Панель управления")
@allure.story("Счётчик тревог")
class TestAlertCounter:
    @allure.title("При глюкозе {value} счётчик тревог увеличивается с 0 до 1")
    @pytest.mark.parametrize(
        "value",
        [
            pytest.param("4.4", id="below-lower-threshold"),
            pytest.param("10.1", id="above-upper-threshold"),
        ],
    )
    def test_abnormal_glucose_increments_alert_counter(self, dashboard, value):
        expect(
            dashboard.alerts_link,
            "У новой помпы не должно быть активных тревог",
        ).not_to_contain_text(NON_ZERO_DIGIT)

        dashboard.send_glucose(value)

        expect(
            dashboard.alerts_counter,
            f"После отправки глюкозы {value} счётчик тревог должен увеличиться до 1",
        ).to_have_text("1")

    @allure.title("При нормальной глюкозе {value} счётчик тревог остаётся нулевым")
    @pytest.mark.parametrize(
        "value",
        [
            pytest.param("4.6", id="above-lower-threshold"),
            pytest.param("9.9", id="below-upper-threshold"),
        ],
    )
    def test_normal_glucose_does_not_increment_alert_counter(self, dashboard, value):
        expect(
            dashboard.alerts_link,
            "У новой помпы не должно быть активных тревог",
        ).not_to_contain_text(NON_ZERO_DIGIT)

        dashboard.send_glucose(value)

        expect(
            dashboard.glucose_value,
            f"На панели должно появиться значение глюкозы {value}",
        ).to_have_text(value)
        expect(
            dashboard.alerts_link,
            f"При нормальной глюкозе {value} тревога не должна появиться",
        ).not_to_contain_text(NON_ZERO_DIGIT)
