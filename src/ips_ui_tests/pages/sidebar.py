import re

import allure
from playwright.sync_api import Page


class Sidebar:
    """Навигация по разделам приложения."""

    def __init__(self, page: Page):
        self.page = page

    def link(self, section: str):
        return self.page.get_by_role("link", name=re.compile(re.escape(section)))

    def heading(self, name: str):
        return self.page.get_by_role("heading", name=name)

    @allure.step("Открыть раздел «{section}»")
    def open_section(self, section: str):
        self.link(section).click()
