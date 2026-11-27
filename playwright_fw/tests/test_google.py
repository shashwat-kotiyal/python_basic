import re
from playwright.sync_api import Page, expect

def test_google_search(page: Page):
    # Go to https://www.google.com/
    page.wait_for_timeout(3000)
    page.goto("https://www.google.com/ncr")

    page.wait_for_event("load")
    title = page.title()
    assert "Google" in title, f"Expected 'Google' in title, but got '{title}'"

    # # Click [aria-label="Search"]
    # page.locator("[aria-label=\"Search\"]").click()

    # # Fill [aria-label="Search"]
    # page.locator("[aria-label=\"Search\"]").fill("playwright")

    # # Press Enter
    # page.locator("[aria-label=\"Search\"]").press("Enter")

    page.get_attribute("combox", name="Search").fill("playwright python")
    page.keyboard.press("Enter")

    expect(page).to_have_title(re.compile(r"playwright",re.IGNORECASE))

    # # Click text=Playwright: Fast and reliable end-to-end testing for modern web apps
    # page.locator("text=Playwright: Fast and reliable end-to-end testing for modern web apps").click()

    # # Expect the URL to contain "https://playwright.dev/"
    # expect(page).to_have_url(re.compile(r"https://playwright.dev/.*"))

    # try:
    #     page.get_by_role("button", name="Accept all").click()

    # except:
    #     print("No pop up to expect")

