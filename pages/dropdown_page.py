class DropdownPage:
    def __init__(self, page):
        self.page = page
        
    def navigate(self, url):
        # 打开下拉菜单页面
        self.page.goto(url)
    
    def select_by_value(self,value):
        # 根据value选择下拉菜单选项
        self.page.locator("#dropdown").select_option(value)
    
    def get_selected_option(self):
        #获取当前选中的下拉菜单选项
        return self.page.locator("#dropdown option:checked").text_content()
    
