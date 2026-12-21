from urllib.parse import quote

import allure
from playwright.sync_api import APIRequestContext, APIResponse


class PumpsClient:
    def __init__(self, request: APIRequestContext, base_url: str):
        self.request = request
        self.base_url = base_url.rstrip("/")

    def _url(self, pump_id: str, path: str) -> str:
        return f"{self.base_url}/api/v1/pumps/{quote(pump_id, safe='')}/{path}"

    def _check_response(self, response: APIResponse, action: str):
        if not response.ok:
            raise RuntimeError(f"{action}: HTTP {response.status}")

    @allure.step("Очистить тревоги помпы {pump_id}")
    def clear_alerts(self, pump_id: str):
        response = self.request.delete(self._url(pump_id, "alerts/all"), timeout=10000)
        self._check_response(response, f"Не удалось очистить тревоги помпы {pump_id}")

    @allure.step("Остановить сценарий помпы {pump_id}")
    def stop_scenario(self, pump_id: str):
        response = self.request.post(self._url(pump_id, "scenario/stop"), timeout=10000)
        self._check_response(response, f"Не удалось остановить сценарий помпы {pump_id}")

    @allure.step("Получить настройки помпы {pump_id}")
    def get_settings(self, pump_id: str) -> dict:
        response = self.request.get(self._url(pump_id, "settings"), timeout=10000)
        self._check_response(response, f"Не удалось получить настройки помпы {pump_id}")
        settings = response.json()
        settings.pop("range", None)
        return settings

    @allure.step("Восстановить настройки помпы {pump_id}")
    def restore_settings(self, pump_id: str, settings: dict):
        response = self.request.post(
            self._url(pump_id, "settings"), data=settings, timeout=10000
        )
        self._check_response(response, f"Не удалось восстановить настройки помпы {pump_id}")
