
import re
import pytest
from playwright.sync_api import Page, expect, sync_playwright


@pytest.mark.parametrize(
        "username,password",
        [ ("Admin", "admin123"), ("Admin1", "admin123")],
)
def test_example(page:Page, username,password) ->None:
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").click()        #HTML mein <input> ka default type text hota hai. inspect me nahi dikhega
                                                                #ARIA ka full form hai Accessible Rich Internet Applications.
    page.get_by_role("textbox", name="Username").fill(username)
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()



def get_csv_data()->list:
    import csv
    data = []
    with open("./test_data/data.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)  # Skip the header row
        for row in reader:
            data.append((row[0], row[1]))  # Assuming username is in column 0 and password is in column 1
    return data


@pytest.mark.parametrize("username,password", get_csv_data())
def test_example_csv(page: Page, username, password) -> None:
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").click()
    page.get_by_role("textbox", name="Username").fill(username)
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()


def get_json_data() -> list:
    import json
    with open("./test_data/test_data.json", "r") as file:
        data = json.load(file)
    return [(item["username"], item["password"]) for item in data]

@pytest.mark.parametrize(
    "username,password",get_json_data())
def test_example_json(page: Page, username,password) -> None:
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").click()
    page.get_by_role("textbox", name="Username").fill(username)
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()



