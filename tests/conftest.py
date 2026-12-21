import os
from uuid import uuid4

import pytest
from playwright.sync_api import sync_playwright

from ips_ui_tests.api import PumpsClient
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
def pumps_client(page, base_url):
    return PumpsClient(page.request, base_url)


@pytest.fixture
def dashboard(page, pump_id, base_url, pumps_client):
    dashboard = DashboardPage(page, base_url)
    try:
        dashboard.open()
        dashboard.select_pump(pump_id)
        yield dashboard
    finally:
        pumps_client.clear_alerts(pump_id)


@pytest.fixture
def sidebar(dashboard):
    return Sidebar(dashboard.page)


@pytest.fixture
def alerts_page(sidebar, page):
    return AlertsPage(page)


@pytest.fixture
def telemetry_page(sidebar, page, pumps_client, pump_id):
    telemetry = TelemetryPage(page)
    try:
        sidebar.open_section("Телеметрия")
        yield telemetry
    finally:
        if telemetry.start_attempted and not telemetry.stopped:
            pumps_client.stop_scenario(pump_id)


@pytest.fixture
def settings_page(sidebar, page, pumps_client, pump_id):
    original = pumps_client.get_settings(pump_id)
    try:
        sidebar.open_section("Настройки")
        yield SettingsPage(page)
    finally:
        pumps_client.restore_settings(pump_id, original)
