class CartPage:
    def __init__(self,page):
        self.cartIcon = page.locator('.shopping_cart_link')
        self.cartTitle = page.locator('.title')
        self.cartBadge = page.locator('.shopping_cart_badge')
        self.removeBox = page.locator('#remove-sauce-labs-backpack')
        self.cartItemName = page.locator('.inventory_item_name')
        self.cartItemPrice = page.locator('.inventory_item_price')
        self.continueShoppingBtn = page.locator('#continue-shopping')
        self.checkOutBtn = page.locator('#checkout')

    def click_on_cart_icon(self):
        self.cartIcon.click()
    def click_on_Remove_Button(self):
        self.removeBox.click()
    def click_On_Continue_Shopping(self):
        self.continueShoppingBtn.click()
    def click_On_CheckOutBtn(self):
        self.checkOutBtn.click()
        

    

        