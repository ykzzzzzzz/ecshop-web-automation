import pytest
from ecshop_project.script import log
from ecshop_project.tools import Tools,read_json
from ecshop_project.page.page_register import PageRegister
from ecshop_project.config import phone1,phone2
import allure
from ecshop_project.utils.db_utils import DBUtils
success_data = read_json("reg.json")
failed_data = read_json("reg_failed.json")
class TestRegister:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.page_register = PageRegister(Tools.get_driver())
        self.db = DBUtils()
    @allure.feature("用户模块")
    @allure.title("前台注册")
    @allure.story("正确注册")
    @pytest.mark.parametrize("password,mas,pass_answer",success_data)
    def test_01_register(self,reset,go_register,mas,pass_answer,phone1,password):
        self.page_register.register(password=password,phone=phone1,mas=mas,pass_answer=pass_answer,confirm_password=password,MSN=None)
        result =self.page_register.get_result()
        log.info(result)
        assert "成功" in result
        # 断言数据库
        email = phone1 + "@qq.com"
        username = phone1
        db_result = self.db.get_user_by_register_info(user_name=username,email=email,mobile_phone=phone1)
        assert db_result is not None
        assert db_result['user_name'] == phone1
        assert db_result["email"] == email
        assert db_result["mobile_phone"] == phone1


    @allure.feature("用户模块")
    @allure.title("前台注册")
    @allure.story("错误注册")
    @pytest.mark.parametrize("password,confirm_password,mas,MSN,pass_answer,result_type,expected",failed_data)
    def test_02_register_failed(self,reset,go_register,mas,pass_answer,result_type,expected,password,phone2,confirm_password,MSN):
        self.page_register.register(password=password,phone=phone2,mas=mas,pass_answer=pass_answer,confirm_password=confirm_password,MSN=MSN)
        result =self.page_register.failed_result()
        log.info(f"失败信息是{result}")
        assert expected in result

