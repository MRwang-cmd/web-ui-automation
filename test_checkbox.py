import allure
from pages.checkbox_page import CheckboxPage

@allure.feature("复选框操作")
@allure.story("选中第一个复选框")
def test_check_first_checkbox(browser, base_url):
    #打开复选框页面第一个复选框初始未钩上 → 选中第一个复选框 → 断言第一个复选框被选中
    page = browser
    checkbox_page = CheckboxPage(page)
    checkbox_page.navigate(f"{base_url}/checkboxes")

   #初始状态断言：第一个复选框未被选中
    assert not checkbox_page.is_checked(0), "第一个复选框初始应未被选中"
    
    #操作：选中第一个复选框
    checkbox_page.check_first()

    assert checkbox_page.is_checked(0) is True, "第一个复选框应被选中"

@allure.feature("复选框操作")
@allure.story("取消选中第二个复选框")
def test_uncheck_second_checkbox(browser, base_url):
    #打开复选框页面第二个复选框初始钩上 → 取消选中第二个复选框 → 断言第二个复选框未被选中
    page = browser
    checkbox_page = CheckboxPage(page)
    checkbox_page.navigate(f"{base_url}/checkboxes")

    #初始状态断言：第二个复选框被选中
    assert checkbox_page.is_checked(1), "第二个复选框初始应被选中"

    #操作：取消选中第二个复选框
    checkbox_page.uncheck_second()

    assert not checkbox_page.is_checked(1), "第二个复选框应未被选中"

