# Web UI 自动化测试项目

基于 Python + Pytest + Playwright + Allure 搭建的 Web UI 自动化测试项目，对 Web 页面交互（登录、下拉框、复选框等）进行 UI 自动化测试，共 **7 条**用例。

## 技术栈

| 组件 | 用途 |
|------|------|
| Python 3.13 | 编程语言 |
| Pytest 9.1 | 测试框架 |
| Playwright 1.55 | 浏览器自动化 |
| Allure 2.43 | 测试报告 |
| JSON | 配置与测试数据 |

## 项目结构

```
web_ui_automation/
├── test_login.py          # 登录功能测试用例（3条）
├── test_dropdown.py       # 下拉框操作测试用例（2条）
├── test_checkbox.py       # 复选框操作测试用例（2条）
├── conftest.py            # fixture（浏览器、配置、失败截图）
├── pages/
│   ├── __init__.py
│   ├── login_page.py      # 登录页 Page Object
│   ├── dropdown_page.py   # 下拉框页 Page Object
│   └── checkbox_page.py   # 复选框页 Page Object
├── config.json           # URL、账号等公共配置
├── allure-results/       # Allure 原始报告数据
├── screenshots/          # 失败自动截图
├── requirements.txt      # 依赖清单
└── README.md
```

## 测试范围

### 登录功能（feature）
- 正确账号密码登录成功
- 错误密码登录失败
- 空白用户名登录失败

### 下拉框操作（feature）
- 选择指定选项（Option 2），验证选中结果
- 页面打开后验证默认选项不为空

### 复选框操作（feature）
- 勾选未选中的复选框，验证状态变更
- 取消已选中的复选框，验证状态变更

## 快速开始

```bash
# 1. 创建虚拟环境
python -m venv venv
venv\Scripts\activate

# 2. 安装依赖
pip install -r requirements.txt

# 3. 安装 Playwright 浏览器
playwright install chromium

# 4. 运行测试
pytest -v

# 5. 生成 Allure 报告
pytest -v --alluredir=./allure-results --clean-alluredir
allure serve ./allure-results
```

## 被测网站

[the-internet.herokuapp.com](https://the-internet.herokuapp.com/) — 开源 Web 自动化练习站，提供多种交互场景。

## 项目亮点

- **Page Object 模式**：页面元素与操作封装为独立类，页面变动时只需修改一处
- **配置与代码分离**：URL、账号等信息通过 config.json 管理，测试代码不硬编码
- **失败自动截图**：用例失败时自动截取页面状态，附加到 Allure 报告中便于定位问题
- **数据驱动**：测试数据与代码分离，新增用例只需修改 JSON 文件
- **可视化报告**：Allure 报告按 feature/story 分组，可追溯每条用例的执行结果
