import allure
from pages.login_page import LoginPage

@allure.feature("登录功能")
@allure.story("正确账号密码登录成功")
def test_login_success(browser, base_url,):
    #使用正确账号密码，登录后跳转到 Secure Area
    page = browser
    login_page = LoginPage(page)
    login_page.navigate(f"{base_url}/login")
    login_page.login("tomsmith", "SuperSecretPassword!")
    
    # 验证：跳转到 /secure 页面
    assert page.url.endswith("/secure"), f"未跳转到 secure 页面，当前URL: {page.url}"

    # 验证：页面显示登录成功提示
    flash = login_page.get_flash_message()
    assert "You logged into a secure area!" in flash, f"未显示登录成功提示: {flash}"


@allure.feature("登录功能")
@allure.story("错误密码登录失败")
def test_login_wrong_password(browser, base_url):
    #使用错误密码，登录失败并显示错误提示
    page = browser
    login_page = LoginPage(page)
    login_page.navigate(f"{base_url}/login")

    login_page.login("tomsmith", "wrong_password")

    # 验证：仍在登录页面
    assert "/login" in page.url, "应停留在登录页"

    # 验证：显示密码错误提示
    flash = login_page.get_flash_message()
    assert "Your password is invalid!" in flash


@allure.feature("登录功能")
@allure.story("空白账号登录失败")
def test_login_empty_username(browser, base_url):
   #不填用户名，提交后显示错误提示
    page = browser
    login_page = LoginPage(page)
    login_page.navigate(f"{base_url}/login")

    login_page.login("", "SuperSecretPassword!")

    # 验证：显示用户名错误提示
    flash = login_page.get_flash_message()
    assert "Your username is invalid!" in flash
