import allure
import pytest
from playwright.sync_api import expect


@allure.epic("Симулятор помпы")
@allure.feature("Панель управления")
@allure.story("Текущий уровень глюкозы")
class TestGlucoseDisplay:
    @allure.title("Значение глюкозы {value} отображается с подписью {level}")
    @pytest.mark.parametrize(
        ("value", "level"),
        [
            pytest.param("4.4", "Низкий", id="below-lower-threshold"),
            pytest.param("4.5", "Норма", id="at-lower-threshold"),
            pytest.param("4.6", "Норма", id="above-lower-threshold"),
            pytest.param("9.9", "Норма", id="below-upper-threshold"),
            pytest.param("10.0", "Норма", id="at-upper-threshold"),
            pytest.param("10.1", "Высокий", id="above-upper-threshold"),
        ],
    )
    def test_dashboard_shows_glucose_and_level(self, dashboard, value, level):
        dashboard.send_glucose(value)

        expect(
            dashboard.glucose_value,
            f"На панели должно появиться значение глюкозы {value}",
        ).to_have_text(value)
        expect(
            dashboard.glucose_level,
            f"Для глюкозы {value} ожидалась подпись «{level}»",
        ).to_have_text(level)
