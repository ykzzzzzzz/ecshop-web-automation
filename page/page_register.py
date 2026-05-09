import time

from selenium.webdriver.common.by import By

from ecshop_project.base.page_base import BasePage


class PageRegister(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        self.username = (By.NAME, 'username')
        self.password = (By.NAME, 'password')
        self.email = (By.NAME, 'email')
        self.confirm_password = (By.NAME, 'confirm_password')
        self.MSN = (By.NAME, 'extend_field1')
        self.QQ = (By.NAME, 'extend_field2')
        self.work_phone = (By.NAME, 'extend_field3')
        self.family_phone = (By.NAME, 'extend_field4')
        self.phone = (By.NAME, 'extend_field5')
        self.select_mas = (By.NAME, 'sel_question')
        self.passwd_answer = (By.NAME, 'passwd_answer')
        self.submit_btn = (By.NAME, 'Submit')
        self.result = (By.CSS_SELECTOR, ".boxCenterList.RelaArticle > div > p")

    def register(self,password,phone,mas,pass_answer,confirm_password,MSN):
        self.input_text(self.username,phone)
        self.input_text(self.password,password)
        self.input_text(self.email, phone + "@qq.com")
        if MSN is None:
            self.input_text(self.MSN, phone + "@qq.com")
        else:
            self.input_text(self.MSN, MSN)
        self.input_text(self.QQ,phone)
        self.input_text(self.confirm_password,confirm_password)
        self.input_text(self.work_phone,phone)
        self.input_text(self.family_phone,phone)
        self.input_text(self.phone,phone)
        if mas is not  None:
            self.select(self.select_mas,mas)
        self.input_text(self.passwd_answer,pass_answer)
        self.click(self.submit_btn)
    def get_result(self):
        self.wait_present(self.result)
        return self.find(self.result).text
    def failed_result(self):
        return self.accept_alert()




