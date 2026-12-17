import os
from uuid import uuid4

import pytest
from playwright.sync_api import sync_playwright

from ips_ui_tests.pages.alerts import AlertsPage
from ips_ui_tests.pages.dashboard import DashboardPage
from ips_ui_tests.pages.settings import SettingsPage
from ips_ui_tests.pages.sidebar import Sidebar
from ips_ui_tests.pages.telemetry import TelemetryPage


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        yield browser
        browser.close()


@pytest.fixture
def browser_context(browser):
    context = browser.new_context()
    yield context
    context.close()


@pytest.fixture
def page(browser_context):
    page = browser_context.new_page()
    yield page
    page.close()


@pytest.fixture
def pump_id():
    return f"ui_{uuid4().hex}"


@pytest.fixture
def base_url():
    return os.environ.get("IPS_BASE_URL", "https://ips.alexgallax-edu.ru").rstrip("/")


@pytest.fixture
def dashboard(page, pump_id, base_url):
    dashboard = DashboardPage(page, base_url)
    try:
        dashboard.open()
        dashboard.select_pump(pump_id)
        yield dashboard
    finally:
        response = page.request.delete(
            f"{base_url.rstrip('/')}/api/v1/pumps/{pump_id}/alerts/all",
            timeout=10000,
        )
        assert response.ok, (
            f"Не удалось очистить тревоги помпы {pump_id}: HTTP {response.status}"
        )


@pytest.fixture
def sidebar(dashboard):
    return Sidebar(dashboard.page)


@pytest.fixture
def alerts_page(sidebar, page):
    return AlertsPage(page)


@pytest.fixture
def telemetry_page(sidebar, page, base_url, pump_id):
    telemetry = TelemetryPage(page)
    try:
        sidebar.open_section("Телеметрия")
        yield telemetry
    finally:
        if telemetry.start_attempted and not telemetry.stopped:
            response = page.request.post(
                f"{base_url}/api/v1/pumps/{pump_id}/scenario/stop", timeout=10000
            )
            assert response.ok, (
                f"Не удалось остановить сценарий помпы {pump_id}: HTTP {response.status}"
            )


@pytest.fixture
def settings_page(sidebar, page, base_url, pump_id):
    url = f"{base_url}/api/v1/pumps/{pump_id}/settings"
    response = page.request.get(url, timeout=10000)
    assert response.ok, f"Не удалось получить настройки помпы: HTTP {response.status}"
    original = response.json()
    original.pop("range", None)
    try:
        sidebar.open_section("Настройки")
        yield SettingsPage(page)
    finally:
        restored = page.request.post(url, data=original, timeout=10000)
        assert restored.ok, f"Не удалось восстановить настройки: HTTP {restored.status}"
