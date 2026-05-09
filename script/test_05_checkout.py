from ecshop_project.page.page_check_out import PageCheckout
from ecshop_project.page.page_login import PageLogin
from ecshop_project.tools import Tools
import allure
from ecshop_project.page.page_cart import PageCart
from ecshop_project.conftest import go_base, reset
from ecshop_project.page.page_search import PageSearch
from ecshop_project.page.page_goods_detail import PageGoodsDetail
from ecshop_project.script import log
import pytest
class TestCheckOut:
    @pytest.fixture(autouse=True)
    def setup(self):
        driver = Tools.get_driver()
        self.page_cart = PageCart(driver)
        self.page_search = PageSearch(driver)
        self.page_goods_detail = PageGoodsDetail(driver)
        self.page_check_out = PageCheckout(driver)
        self.page_login = PageLogin(driver)
    def add_goods_by_search_index(self,keyword, quantity, index):
        self.page_search.normal_search(category_text=None, keyword=keyword)
        total = self.page_search.search_goods_numbers()
        log.info(f"结果数量是{total}")
        assert total > index

        good_mas = self.page_goods_detail.choose_goods_href_by_index(index)
        assert good_mas["href"] in good_mas["current_url"]
        detail_good_name = good_mas["detail_good_name"]
        assert self.page_cart.add_cart(detail_good_name,quantity) == detail_good_name
        return detail_good_name
        # 购物车页面
    @allure.feature("结算模块")
    @allure.story("游客结算身份选择")
    @allure.title("游客点击去结算后进入登录注册与匿名购买选择页")
    def  test_01_guest_checkout(self,go_base,reset):
        #游客状态添加一个商品至购物车
        self.add_goods_by_search_index("耳机",1,0)
        self.page_cart.go_checkout()
        assert self.page_check_out.guest_go_check_out_without_login()

    @allure.feature("结算模块")
    @allure.story("登录结算身份选择")
    @allure.title("登录状态点击去结算后进入地址填写页")
    def test_02_login_check_out(self,go_login,reset):
        self.page_login.login("19056476276","123456")
        assert self.page_login.result()
        #回到主页
        self.add_goods_by_search_index("耳机",1,1)
        self.page_cart.go_checkout()
        assert self.page_check_out.login_go_check_out()







