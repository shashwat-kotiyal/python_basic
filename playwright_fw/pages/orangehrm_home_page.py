
from playwright.sync_api import Page, expect

class HomePage:
    def __init__(self, page):
        self.page = page
        self.upgrade_button = page.get_by_role("button",name="Upgrade")
        self.performance_link= page.get_by_role("link", name="Performance")
        self.dashboard_link = page.get_by_role("link", name="Dashboard")
        self.logout_link = page.get_by_role("link", name="Logout")

    def click_welcome(self):
        self.welcome_link.click()

    def click_logout(self):
        self.logout_link.click()

    def is_upgrade_button_visible(self):
        #return expect(self.page.get_by_role("heading", name="Dashboard")).to_be_visible()
        expect(self.upgrade_button).to_be_visible()

    def click_performence(self):
        self.performance_link.click()

    def click_dashboard(self):
        self.dashboard_link.click()
        