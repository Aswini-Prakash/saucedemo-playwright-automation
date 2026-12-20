class CheckoutPage:
    def __init__(self, page):
        self.page = page
        self.pageTitle = page.locator('.title')