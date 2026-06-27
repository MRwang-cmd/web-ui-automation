class CheckboxPage:
    def __init__(self, page):
        self.page = page
    
    def navigate(self, url):
        # 打开复选框页面
        self.page.goto(url)
    
    def check_first(self):
        # 选中第一个复选框
        self.page.locator("[type=checkbox]").nth(0).check()
        
    def uncheck_second(self):
        # 取消选中第二个复选框
        self.page.locator("[type=checkbox]").nth(1).uncheck()
    
    def is_checked(self, index):
        # 检查指定索引的复选框是否被选中
        return self.page.locator("[type=checkbox]").nth(index).is_checked()