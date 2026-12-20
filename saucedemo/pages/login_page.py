from config.config import base_url

class LoginPage:
    def __init__(self,page):
        self.page = page

        self.usernameBox = page.locator("#user-name")
        self.passwordBox = page.locator("#password")
        self.loginBtn = page.locator("#login-button")
        self.errorMsg = page.locator("[data-test='error']")
        

    #open application
    def open(self):
        self.page.goto(base_url) 

    #perform login activity
    def login(self,username,password):
        self.usernameBox.fill(username)
        self.passwordBox.fill(password)
        self.loginBtn.click()