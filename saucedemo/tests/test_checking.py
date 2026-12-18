from playwright.sync_api import Page,expect

def test_cheking_fllow(page:Page):
    page.goto("https://www.saucedemo.com/")

    expect(page).to_have_title("Swag Labs")

    login_btn= page.get_by_placeholder("Username")
    expect(login_btn).to_be_visible