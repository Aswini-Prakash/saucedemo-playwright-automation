from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.product_page import ProductPage

def test_TC_PRD_001_validateProduct_page(page):
    loginPage = LoginPage(page)
    productPage = ProductPage(page)

    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    expect(page).to_have_title("Swag Labs")
    expect(productPage.productHeading).to_be_visible()
    expect(productPage.listContainer).to_be_visible()

def test_TC_PRD_002_verify_product_details(page):
    loginPage = LoginPage(page)
    productPage = ProductPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    expect(page).to_have_title("Swag Labs")
    productPage.click_on_product()
    expect(productPage.productDetails).to_be_visible()

def test_TC_PRD_003_verify_product_count(page):
    loginPage = LoginPage(page)
    productPage = ProductPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    count = productPage.verify_total_count()
    print("Total product is ",count)
    expect(productPage.productItem).to_have_count(6)

def test_TC_PRD_004_SortWith_Price_High_To_Low(page):
    loginPage = LoginPage(page)
    productPage = ProductPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage.select_sort_option("hilo")
    #page.wait_for_timeout(5000)
    price = productPage.get_product_price()
    print("price --->",price)
    # Convert string prices into float values
    actual_price = [float(p.replace("$", "")) for p in price]   
    expected_price = sorted(actual_price,reverse= True)
    assert actual_price == expected_price, f"Price sorting failed. Expected: {expected_price}, Actual: {actual_price}"

def test_TC_PRD_005_SortWith_Price_Low_To_High(page):
    loginPage = LoginPage(page)
    productPage = ProductPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage.select_sort_option("lohi")
    page.wait_for_timeout(5000)
    price = productPage.get_product_price()
    print("price --->",price)
    actual_price = [float(p.replace("$","")) for p in price]
    expected_price = sorted(actual_price)
    #print(expected_price)
    assert actual_price == expected_price, f"Price sorting failed. Expected: {expected_price}, Actual: {actual_price}"

def test_TC_PRD_006_SortWith_Name_A_To_Z(page):
    loginPage = LoginPage(page)
    productPage = ProductPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage.select_sort_option("az")
    page.wait_for_timeout(5000)
    product_name = productPage.get_product_names()
    print(product_name)
    sorted_names = sorted(product_name)
    assert product_name == sorted_names, f"Name sorting failed. Expected: {sorted_names}, Actual: {product_name}"

def test_TC_PRD_007_SortWith_Name_Z_To_A(page):
    loginPage = LoginPage(page)
    productPage = ProductPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    productPage.select_sort_option("za")
    page.wait_for_timeout(5000)
    product_name = productPage.get_product_names()
    print(product_name)
    sorted_names = sorted(product_name,reverse=True)
    assert product_name == sorted_names, f"Name sorting failed. Expected: {sorted_names}, Actual: {product_name}"

def test_TC_PRD_008_Verify_Product_Img(page):
    loginPage = LoginPage(page)
    productPage = ProductPage(page)
    loginPage.open()
    loginPage.login("standard_user","secret_sauce")
    assert productPage.get_product_img(), "Product images are not displayed correctly"


