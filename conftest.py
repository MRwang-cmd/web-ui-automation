import json
import allure
import pytest
from pathlib import Path
from playwright.sync_api import sync_playwright

#brower fixture 1
@pytest.fixture(scope="function")
def browser():
    #每个测试函数启动一个独立浏览器上下文，用例间互不影响
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()
#2
@pytest.fixture(scope="session")
def config():
    #整个测试会话中只读取一次配置文件
    config_path = Path(__file__).parent / "config.json"
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)

@pytest.fixture
def base_url(config):
    return config["base_url"]

#3失败截图
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    #在测试失败时截图并附加到Allure报告中
    outcome = yield
    report = outcome.get_result()
   # 只在用例执行阶段（call）且失败时截图
    if report.when == "call" and report.failed:
        page = item.funcargs.get("browser")
        if page:
            screenshot_dir = Path(__file__).parent / "screenshots"
            screenshot_dir.mkdir(exist_ok=True)
            screenshot_path = screenshot_dir / f"{item.name}.png"
            page.screenshot(path=str(screenshot_path))
            allure.attach(
                page.screenshot(),
                name="失败截图",
                attachment_type=allure.attachment_type.PNG,
            )