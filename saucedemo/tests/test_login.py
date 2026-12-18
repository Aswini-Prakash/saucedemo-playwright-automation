from playwright.sync_api import Page,expect
import pytest
import json

from pages.login_page import LoginPage

def test_TC_LOGIN_001_valid_login(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    expect(page).to_have_title("Swag Labs")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

@pytest.mark.parametrize("username,password",
                         [("user","123"),
                          ("user45","secret_sauce"),
                          ("standard_user","123")
                         ]
                        )
def test_invalid_login(page,username,password):

    # Create Login Page object
    login_page = LoginPage(page)

    # Open application
    login_page.open()

    # Enter invalid credentials
    login_page.login(username,password)

    # Verify error message
    expect(login_page.errorMsg).to_have_text("Epic sadface: Username and password do not match any user in this service")

# def test_invalid_usernameAnd_valid_password(page):
#     login_page = LoginPage(page)

#     login_page.open()
#     login_page.login("user45","secret_sauce")
#     expect(login_page.errorMsg).to_have_text("Epic sadface: Username and password do not match any user in this service")

# def test_valid_usernameAnd_invailid_password(page):
#     login_page = LoginPage(page)
#     login_page.open()
#     login_page.login("standard_user","123")
#     expect(login_page.errorMsg).to_have_text("Epic sadface: Username and password do not match any user in this service")
    
def test_TC_LOGIN_005_locked_user(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("locked_out_user","secret_sauce")
    expect(login_page.errorMsg).to_have_text("Epic sadface: Sorry, this user has been locked out.")

with open("test_data/login_data.json", "r", encoding="utf-8") as file:
    login_data = json.load(file)

@pytest.mark.parametrize("data",login_data)
def test_TC_LOGIN_006_empty_username_And_password(page,data):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(data["username"],data["password"])
    expect(login_page.errorMsg).to_have_text(data["expected_msg"])