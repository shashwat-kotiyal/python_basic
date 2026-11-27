
from playwright.sync_api import Page

from pages.orangehrm_login_page import LoginPage
from pages.orangehrm_home_page import HomePage



def test_example(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")   
    #it works because page is a built-in pytest-playwright fixture. It automatically manages the browser, browser context, and page for you.
    #not works is only playwright is isntalled
    login_page = LoginPage(page)
    home_page = HomePage(page)

    #login_page.login("Admin", "admin123")
    login_page.enter_usrname("Admin")
    login_page.enter_password("admin123")
    login_page.click_login()
    #expect(home_page.is_upgrade_button_visible()).to_be_true()
    home_page.is_upgrade_button_visible()

    home_page = HomePage(page)
    home_page.click_performence()
    home_page.click_dashboard()
    #home_page.click_logout()