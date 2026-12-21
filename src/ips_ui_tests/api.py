from urllib.parse import quote

import allure
from playwright.sync_api import APIRequestContext


class PumpsClient:
    def __init__(self, request: APIRequestContext, base_url: str):
        self.request = request
        self.base_url = base_url.rstrip("/")

    def _url(self, pump_id: str, path: str) -> str:
        return f"{self.base_url}/api/v1/pumps/{quote(pump_id, safe='')}/{path}"

    @allure.step("Очистить тревоги помпы {pump_id}")
    def clear_alerts(self, pump_id: str):
        response = self.request.delete(self._url(pump_id, "alerts/all"), timeout=10000)
        if not response.ok:
            raise RuntimeError(
                f"Не удалось очистить тревоги помпы {pump_id}: HTTP {response.status}"
            )

    @allure.step("Остановить сценарий помпы {pump_id}")
    def stop_scenario(self, pump_id: str):
        self.request.post(self._url(pump_id, "scenario/stop"), timeout=10000)
