from playwright.sync_api import Page


class AlertsPage:
    def __init__(self, page: Page):
        self.heading = page.get_by_role("heading", name="Активные тревоги")
        self.empty_message = page.get_by_text("Активных тревог нет", exact=True)
        self.body = page.locator("section.pump-card").filter(
            has=self.heading
        ).locator(".pump-card-body")
