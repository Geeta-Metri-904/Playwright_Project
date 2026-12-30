import re
from playwright.sync_api import Page, expect

def test_homepage_navigation(page: Page):
    # 1. Navigate to the URL
    page.goto("https://playwright.dev")

    # 2. Assert the page title contains "Playwright"
    expect(page).to_have_title(re.compile("Playwright"))

    # 3. Locate by accessible role and click
    get_started = page.get_by_role("link", name="Get started")
    get_started.click()

    # 4. Assert the new page heading is visible
    expect(page.get_by_role("heading", name="Installation")).to_be_visible()
