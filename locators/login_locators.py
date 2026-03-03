class LoginLocators:
    USERNAME = "input[name='username']"
    PASSWORD = "input[name='password']"
    LOGIN_BTN = "button[type='submit']"
    DASHBOARD = "h6:has-text('Dashboard')"   # used for assertion after login
