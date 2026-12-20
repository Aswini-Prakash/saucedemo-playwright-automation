from playwright.sync_api import Page,expect

from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_TC_ATC_001_Verify_Cart_Icon(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    cartPage = CartPage(page)
    expect(cartPage.cartIcon).to_be_visible()
def test_TC_ATC_002_Verify_Cart_Title(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    cartPage = CartPage(page)
    cartPage.click_on_cart_icon()
    expect(cartPage.cartTitle).to_have_text("Your Cart")
def test_TC_ATC_003_Add_Product_To_Cart(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage = ProductPage(page)
    productPage.click_on_add_to_cart()
    cartPage = CartPage(page)
    expect(cartPage.cartBadge).to_have_text("1")
    expect(cartPage.removeBox).to_be_visible()
def test_TC_ATC_004_Verify_Product_In_Cart(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage = ProductPage(page)
    productPage.click_on_add_to_cart()
    cartPage = CartPage(page)
    cartPage.click_on_cart_icon()
    expect(cartPage.cartItemName.first).to_have_text("Sauce Labs Backpack")
def test_TC_ATC_005_Verify_Product_Price_In_Cart(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage = ProductPage(page)
    productPage.click_on_add_to_cart()
    cartPage = CartPage(page)
    cartPage.click_on_cart_icon()
    expect(cartPage.cartItemPrice.first).to_have_text("$29.99")
def test_TC_ATC_006_Remove_Product_From_Cart(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage = ProductPage(page)
    productPage.click_on_add_to_cart()
    cartPage = CartPage(page)
    cartPage.click_on_cart_icon()
    #page.wait_for_timeout(5000)
    cartPage.click_on_Remove_Button()
    expect(cartPage.cartBadge).to_have_count(0)
def test_TC_ATC_007_Verify_continue_Shopping(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage = ProductPage(page)
    cartPage = CartPage(page)
    cartPage.click_on_cart_icon()
    cartPage.click_On_Continue_Shopping()
    expect(productPage.productHeading).to_be_visible()
def test_TC_ATC_008_Verify_CheckOut(page):
    loginPage = LoginPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage = ProductPage(page)
    cartPage = CartPage(page)
    cartPage.click_on_cart_icon()
    cartPage.click_On_CheckOutBtn()
    checkoutPage = CheckoutPage(page)
    expect(checkoutPage.pageTitle).to_have_text("Checkout: Your Information")
