from selenium.webdriver.common.by import By

from ecshop_project.base.page_base import BasePage


class PageCheckout(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        self.direct_purchase = (By.XPATH,"//input[@value='不打算登录，直接购买']")
        self.delivery = (By.XPATH,"//input[@value='配送至这个地址']")

    def guest_go_check_out_without_login(self):
        #等待进入登录&注册页面
        self.wait_url_contains("step=login")
        self.click(self.direct_purchase)
        self.wait_present(self.delivery)
        return True
        #填收货人信息网页

    def login_go_check_out(self):
        self.wait_url_contains("step=consignee")
        self.wait_present(self.delivery)
        return True



