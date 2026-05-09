import time
from selenium.webdriver.common.by import By
from ecshop_project.base.page_base import BasePage
from ecshop_project.tools import Tools


class PageLogin(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.name =(By.NAME, 'username')
        self.password =(By.NAME, 'password')
        self.login_btn = (By.CLASS_NAME, 'us_Submit')
        # self.success_login =(By.CSS_SELECTOR,'div[.boxCenterList.RelaArticle]>div>p')
        # self.logout_btn = (By.XPATH, "//a[@href='user.php?act=logout']")
        # self.failed_login = (By.XPATH, "/html/body/div[6]/div/div/div/div/p[1]")
        self.personal_homepage = (By.XPATH, '//font[@id="ECS_MEMBERZONE"]/font/a')
        self.result_mas =(By.CSS_SELECTOR,".boxCenterList.RelaArticle > div > p")
    def get_url(self):
        self.driver.get("http://localhost/ecshop/user.php")


    def login(self,username,password):
        self.input_text(self.name,username)
        self.input_text(self.password,password)
        self.click(self.login_btn)


    # def success_login_text(self):
    #     self.wait_present(self.logout_btn)
    #     return self.find(self.logout_btn).text

    def result_text(self):
        self.wait_present(self.result_mas)
        return self.find(self.result_mas).text

    def empty_user_password(self):
        return self.accept_alert()

    def result(self):
        self.wait_present(self.personal_homepage,10)

        if self.find(self.personal_homepage).text.strip() == "用户中心":
            return True
        else:
            return False



if __name__ == '__main__':
    lg = PageLogin(Tools.get_driver())
    lg.get_url()

    lg.login("19056476276","123456")

    Tools.driver_quit()