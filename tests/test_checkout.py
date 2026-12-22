from playwright.sync_api import Page,expect
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
import allure

@allure.epic("SauceDemo Automation")
@allure.feature("Checkout")
@allure.story("Checkout Information")
@allure.title("TC_CHK_OUT_001 - Verify Checkout Information page")
@allure.description(
    "Verify that the Checkout Information page is displayed correctly.")

def test_TC_CHK_OUT_001_Verify_CheckOutPage_Title(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage = ProductPage(page)
    cartPage = CartPage(page)
    cartPage.click_on_cart_icon()
    cartPage.click_On_CheckOutBtn()
    checkoutPage = CheckoutPage(page)
    expect(checkoutPage.pageTitle).to_have_text("Checkout: Your Information")
def test_TC_CHK_OUT_002_Verify_FirstName_Label_Visible(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage = ProductPage(page)
    cartPage = CartPage(page)
    cartPage.click_on_cart_icon()
    cartPage.click_On_CheckOutBtn()
    checkoutPage = CheckoutPage(page)
    expect(checkoutPage.FirstNameLabel).to_be_visible()
    expect(checkoutPage.FirstNameLabel).to_be_enabled()
def test_TC_CHK_OUT_003_Verify_LastName_Label_Visible(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage = ProductPage(page)
    cartPage = CartPage(page)
    cartPage.click_on_cart_icon()
    cartPage.click_On_CheckOutBtn()
    checkoutPage = CheckoutPage(page)
    expect(checkoutPage.LastNameLabel).to_be_visible()
    expect(checkoutPage.LastNameLabel).to_be_enabled()
def test_TC_CHK_OUT_004_Verify_PostalCode_Label_Visible(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage = ProductPage(page)
    cartPage = CartPage(page)
    cartPage.click_on_cart_icon()
    cartPage.click_On_CheckOutBtn()
    checkoutPage = CheckoutPage(page)
    expect(checkoutPage.PostalCodeLabel).to_be_visible()
    expect(checkoutPage.PostalCodeLabel).to_be_enabled()
def test_TC_CHK_OUT_005_Verify_ContinueBtn_Visible(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage = ProductPage(page)
    cartPage = CartPage(page)
    cartPage.click_on_cart_icon()
    cartPage.click_On_CheckOutBtn()
    checkoutPage = CheckoutPage(page)
    expect(checkoutPage.ContinueBtn).to_be_visible()
    expect(checkoutPage.ContinueBtn).to_be_enabled()