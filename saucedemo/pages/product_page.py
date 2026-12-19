class ProductPage:
    def __init__(self,page):
        self.productHeading = page.locator('span[data-test="title"]')
        self.listContainer = page.locator('select[data-test="product-sort-container"]')
        self.productName = page.locator('.inventory_item_name')
        self.productImg = page.locator('.inventory_item_img')
        self.productPrice = page.locator('.inventory_item_price')
        self.productDetails = page.locator('.inventory_details_name')
        self.productItem = page.locator('.inventory_item')
        self.addToCartBtn = page.locator('#add-to-cart-sauce-labs-backpack')

    def click_on_product(self):
        self.productName.first.click()
    def verify_total_count(self):
        return self.productItem.count()
    def select_sort_option(self,option):
        self.listContainer.select_option(option)
    def click_on_add_to_cart(self):
        self.addToCartBtn.click()
    def get_product_names(self):
        return self.productName.all_text_contents()
    def get_product_price(self):
        return self.productPrice.all_text_contents()
    def get_product_img(self):
        return all(
        self.productImg.nth(i).is_visible()
        for i in range(self.productImg.count())
        )
    




        
