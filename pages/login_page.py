class LoginPage:
    #登陆页面的元素和封装操作
    URL = "/login"
    
    def __init__(self, page):
        self.page = page
    
    def navigate(self,url):
        #打开登陆页面
        self.page.goto(url)
        
    def login(self, username, password):
        #填写用户名和密码并点击登录按钮
        self.page.fill("#username", username)
        self.page.fill("#password", password)
        self.page.click("button[type='submit']")
    
    def get_flash_message(self):
        #获取登录提示信息
        return self.page.text_content("#flash")