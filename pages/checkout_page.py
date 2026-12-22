class CheckoutPage:
    def __init__(self, page):
        self.page = page
        self.pageTitle = page.locator('.title')
        self.FirstNameLabel = page.locator('#first-name')
        self.LastNameLabel = page.locator('#last-name')
        self.PostalCodeLabel = page.locator('#postal-code')
        self.ContinueBtn = page.locator('#continue')
        self.CancelBtn = page.locator('#cancel')


