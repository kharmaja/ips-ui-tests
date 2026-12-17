import allure
import pytest
from playwright.sync_api import expect


@allure.epic("Симулятор помпы")
@allure.feature("Настройки")
class TestSettingsPage:
    @allure.title("Отмена возвращает прежний лимит базальной скорости")
    def test_cancel_basal_limit_change(self, settings_page, sidebar):
        expect(settings_page.heading).to_be_visible()
        expect(settings_page.basal_limit).not_to_have_value("")
        old_limit = settings_page.basal_limit.input_value()
        new_limit = "200" if old_limit != "200" else "250"
        settings_page.fill_basal_limit(new_limit)

        settings_page.cancel()
        sidebar.open_section("Настройки")
        settings_page.page.reload()

        expect(settings_page.basal_limit).to_have_value(old_limit)

    @allure.title("Лимит {limit}% сохраняется после перезагрузки страницы")
    @pytest.mark.parametrize(
        "limit",
        [
            pytest.param("100", id="minimum"),
            pytest.param("350", id="maximum"),
        ],
    )
    def test_save_basal_limit(self, settings_page, limit):
        expect(settings_page.heading).to_be_visible()
        expect(settings_page.basal_limit).not_to_have_value("")
        settings_page.fill_basal_limit(limit)

        response = settings_page.save()
        assert response.ok, f"Не удалось сохранить лимит {limit}%: HTTP {response.status}"
        settings_page.page.reload()

        expect(settings_page.basal_limit).to_have_value(limit)
