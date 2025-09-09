class AuthPage:
    def init(self, browser_page):
        self.browser_page = browser_page

        # Elements
        self.title = browser_page.get_by_text("Nackademin Course App")
        self.username_field = browser_page.get_by_placeholder("Username")
        self.password_field = browser_page.get_by_placeholder("Password")
        self.submit_button = browser_page.locator("button.button-primary")
        self.signup_label = browser_page.get_by_text("Don't have an account?")

    def open(self):
        self.browser_page.goto("http://localhost:5173/")

    def login_as_admin(self, user, pwd):
        self.username_field.fill(user)
        self.password_field.fill(pwd)
        self.submit_button.click()