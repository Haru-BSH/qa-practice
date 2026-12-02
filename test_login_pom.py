from playwright.sync_api import expect


def test_page_title(login_page):
    expect(login_page.page).to_have_title("연습용 로그인")


def test_login_success(login_page):
    login_page.login("qa", "test1234")
    expect(login_page.message).to_have_text("로그인 성공!")


def test_login_wrong_password(login_page):
    login_page.login("qa", "wrong")
    expect(login_page.message).to_have_text("아이디 또는 비밀번호가 올바르지 않습니다.")


def test_login_empty_id(login_page):
    login_page.login("", "")
    expect(login_page.message).to_have_text("아이디를 입력하세요.")
