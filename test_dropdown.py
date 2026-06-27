import allure
from pages.dropdown_page import DropdownPage


@allure.feature("下拉框操作")
@allure.story("选择指定选项")
def test_select_option_2(browser, base_url):
    #打开下拉页面 → 选 Option 2 → 断言选中结果正确
    page = browser
    dropdown_page = DropdownPage(page)
    dropdown_page.navigate(f"{base_url}/dropdown")

    dropdown_page.select_by_value("2")

    selected = dropdown_page.get_selected_option()
    assert selected == "Option 2", f"期望 Option 2，实际: {selected}"


@allure.feature("下拉框操作")
@allure.story("默认选项不为空")
def test_default_option_is_present(browser, base_url):
    #打开下拉页面 → 不操作，只验证有默认选中
    page = browser
    dropdown_page = DropdownPage(page)
    dropdown_page.navigate(f"{base_url}/dropdown")

    selected = dropdown_page.get_selected_option()
    assert selected is not None and len(selected) > 0, "默认应有选中项"
