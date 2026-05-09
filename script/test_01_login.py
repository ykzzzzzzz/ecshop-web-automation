import pytest
from sympy import casoratian

from ecshop_project.tools import Tools, read_json
from ecshop_project.page.page_login import PageLogin
import time
from ecshop_project.script import log
import allure

data = read_json("login.json")
class TestLogin:
    @pytest.fixture(autouse=True)
    def setup_method(self):
        self.page_login = PageLogin(Tools.get_driver())


    # def test_01_login_success(self,reset,go_login):
    #     self.page_login.login(username="19056476276",password="123456")
    #     result = self.page_login.result_text()
    #     log.info(f"登录信息是{result}")
    #     assert "成功" in result
    #
    #
    # def test_02_login_failed(self,reset,go_login):
    #     self.page_login.login(username="19056476276",password="123")
    #     result = self.page_login.result_text()
    #     log.info(f"错误信息是{result}")
    #     assert "错误" in result
    @allure.feature("用户模块")
    @allure.title("前台登录")
    @pytest.mark.parametrize("username,password,result_type,expected",data)
    def test_01_login(self,reset,go_login,username,password,result_type,expected):
        self.page_login.login(username=username,password=password)

        if result_type =="redirect":
            result = self.page_login.result_text()
            log.info(f"登录信息是{result}")
            assert  expected in result
        else:
            result = self.page_login.empty_user_password()
            log.info(f"登录信息是{result}")
            assert expected in result



    # def test_03_login_empty_user_password(self,reset,go_login):
    #     self.page_login.login(username="19056476276",password="")
    #     result = self.page_login.empty_user_password()
    #     assert "不能为空" in result

