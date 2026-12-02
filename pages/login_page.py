from pathlib import Path
from playwright.sync_api import Page

LOGIN_URL = (Path(__file__).parent.parent / "login.html").as_uri()


class LoginPage:
    """로그인 화면 하나를 담당하는 페이지 객체"""

    def __init__(self, page: Page):
        self.page = page
        self.user_input = page.get_by_label("아이디")
        self.pw_input = page.get_by_label("비밀번호")
        self.login_button = page.get_by_role("button", name="로그인")
        self.message = page.locator("#msg")

    def open(self):
        self.page.goto(LOGIN_URL)

    def login(self, user_id: str, password: str):
        self.user_input.fill(user_id)
        self.pw_input.fill(password)
        self.login_button.click()