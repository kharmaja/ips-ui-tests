import os
from uuid import uuid4

import pytest
from playwright.sync_api import sync_playwright

from ips_ui_tests.pages.dashboard import DashboardPage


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
def dashboard(page, pump_id):
    base_url = os.environ.get("IPS_BASE_URL", "https://ips.alexgallax-edu.ru")
    dashboard = DashboardPage(page, base_url)
    dashboard.open()
    dashboard.select_pump(pump_id)
    return dashboard
