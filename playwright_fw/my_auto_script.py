import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.google.com/")
    page.goto("https://www.google.com/?zx=1791628944497")
    page.get_by_role("button", name="Do not use Chrome").click()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").click()
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Username").press("Tab")
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_role("link", name="client brand banner")).to_be_visible()
    page.get_by_role("link", name="Admin").click()
    expect(page.get_by_role("heading", name="Admin")).to_be_visible()
    expect(page.get_by_role("banner")).to_contain_text("User Management")
    page.get_by_role("link", name="PIM").click()
    page.get_by_role("heading", name="PIM").click()
    expect(page.locator("#app")).to_match_aria_snapshot("- heading \"Employee Information\" [level=5]\n- button \"\"\n- separator\n- text: Employee Name\n- textbox \"Type for hints...\"\n- text: Employee Id\n- textbox\n- text: Employment Status -- Select --  Include Current Employees Only  Supervisor Name\n- textbox \"Type for hints...\"\n- text: Job Title -- Select --  Sub Unit -- Select -- \n- separator\n- button \"Reset\"\n- button \"Search\"")
    page.close()
    page.get_by_role()
    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
