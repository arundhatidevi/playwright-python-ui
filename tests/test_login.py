from pages.login_page import LoginPage

def test_valid_login(page):

    login = LoginPage(page)

    login.load()
    login.login("Admin", "admin123")

    login.is_dashboard_visible()
