from ecshop_project.config import LOGIN_URL
from ecshop_project.page.page_cart import PageCart
from ecshop_project.page.page_goods_detail  import PageGoodsDetail
from ecshop_project.page.page_login import PageLogin
from ecshop_project.page.page_search import PageSearch
from ecshop_project.utils.db_utils import DBUtils
from ecshop_project.script import log
from ecshop_project.tools import Tools
import pytest
import allure
class TestCart:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.driver = Tools.get_driver()
        self.page_goods_detail = PageGoodsDetail(self.driver)
        self.page_search = PageSearch(self.driver)
        self.page_cart = PageCart(self.driver)
        self.page_login = PageLogin(self.driver)
        self.db = DBUtils()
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
        #购物车页面
    @allure.feature("购物车模块")
    @allure.story("游客添加单个商品")
    @allure.title("游客添加单个商品到购物车成功")
    def test_01_guest_cart(self,reset,go_base):
        #当前数据库中购物车总量
        max_rec_id_before = self.db.get_cart_max_rec_id()['max_rec_id']
        log.info(f'当前数据库中购物车商品总数是{max_rec_id_before}')
        self.page_search.normal_search(category_text=None,keyword="耳机")
        total=self.page_search.search_goods_numbers()
        log.info(f"搜索后商品种类数量是{total}")
        assert total != 0
        good_detail = self.page_goods_detail.goods_detail()
        assert good_detail["href"] in good_detail["current_url"]
        detail_good_name = good_detail["detail_name"]
        log.info(f"加入购物车的商品名称是{detail_good_name}")
        assert self.page_cart.add_cart(detail_good_name,1) == detail_good_name
        db_result = self.db.get_new_cart_goods_after_rec_id(goods_name=detail_good_name,max_rec_id_before=max_rec_id_before)
        assert db_result is not None
        assert db_result["goods_name"] == detail_good_name
        assert db_result["goods_number"] == 1

    @allure.feature("购物车模块")
    @allure.story("游客添加多个商品")
    @allure.title("游客连续添加两个不同商品到购物车成功")
    def test_02_multiple_goods_cart_guest(self,reset,go_base):
        max_rec_id_before = self.db.get_cart_max_rec_id()['max_rec_id']
        log.info(f'第一次添加前的最大rec_id是{max_rec_id_before}')
        self.page_search.normal_search(category_text=None,keyword="耳机")
        total =self.page_search.search_goods_numbers()
        log.info(f"结果数量是{total}")
        assert total >= 2
        good_mas = self.page_goods_detail.choose_goods_href_by_index(0)
        assert good_mas["href"] in good_mas["current_url"]
        detail_good_name = good_mas["detail_good_name"]
        assert self.page_cart.add_cart(detail_good_name,1) == detail_good_name
        db_result = self.db.get_new_cart_goods_after_rec_id(goods_name=detail_good_name,max_rec_id_before=max_rec_id_before)
        assert db_result is not None
        assert db_result["goods_name"] == detail_good_name
        assert db_result["goods_number"] == 1
        #第二次添加
        max_rec_id_before_1 = self.db.get_cart_max_rec_id()['max_rec_id']
        log.info(f'第二次添加前的最大rec_id是{max_rec_id_before_1}')
        assert max_rec_id_before_1 > max_rec_id_before
        self.page_search.normal_search(category_text=None, keyword="耳机")
        good_mas_1 = self.page_goods_detail.choose_goods_href_by_index(1)
        assert good_mas_1["href"] in good_mas_1["current_url"]
        detail_good_name_1 = good_mas_1["detail_good_name"]
        assert self.page_cart.add_cart(detail_good_name_1,1) == detail_good_name_1
        db_result_1 = self.db.get_new_cart_goods_after_rec_id(goods_name=detail_good_name_1, max_rec_id_before=max_rec_id_before_1)
        assert db_result_1 is not None
        assert db_result_1["goods_name"] == detail_good_name_1
        assert db_result_1["goods_number"] == 1
    @allure.feature("购物车模块")
    @allure.story("游客添加多个商品_simply")
    @allure.title("游客连续添加两个不同商品到购物车成功_simply")
    def test_03_simplify_multiple_goods_cart_guest(self,reset,go_base):
        #第一次加入购物车前查数据库
        first_max_rec_id = self.db.get_cart_max_rec_id()['max_rec_id']
        log.info(f'第一次添加前的最大rec_id是{first_max_rec_id}')
        first_good_name = self.add_goods_by_search_index("耳机",1,0)
        db_result = self.db.get_new_cart_goods_after_rec_id(goods_name=first_good_name,max_rec_id_before=first_max_rec_id)
        assert db_result is not None
        assert db_result["goods_name"] == first_good_name
        assert db_result["goods_number"] == 1
        #第二次加入购物车前查数据库
        second_max_rec_id = self.db.get_cart_max_rec_id()['max_rec_id']
        log.info(f'第二次添加前的最大rec_id是{second_max_rec_id}')
        second_good_name = self.add_goods_by_search_index("耳机",1,1)
        assert first_good_name != second_good_name
        db_result_1 = self.db.get_new_cart_goods_after_rec_id(goods_name=second_good_name,max_rec_id_before=second_max_rec_id)
        assert db_result_1 is not None
        assert db_result_1["goods_name"] == second_good_name
        assert db_result_1["goods_number"] == 1

    @allure.feature("购物车模块")
    @allure.story("游客加购后登录保留")
    @allure.title("游客加购多个商品后登录，购物车商品仍然保留")
    def test_04_guest_cart_keep_after_login(self,reset,go_base):
        first_good_name = self.add_goods_by_search_index("耳机", 1,0)
        second_good_name = self.add_goods_by_search_index("耳机", 1,1)
        self.driver.get(LOGIN_URL)
        self.page_login.login("19056476276","123456")
        result = self.page_login.result()
        log.info(f"登录状态是{result}")
        assert  result is True
        self.page_cart.open_base_url()
        assert "flow.php" in self.page_cart.go_cart_from_home()
        texts = self.page_cart.get_cart_goods_names()
        log.info(f"游客状态下的购物车商品名称是{first_good_name}和{second_good_name}")
        log.info(f"登录状态下的购物车商品名称是{texts[0]}和{texts[1]}")
        assert first_good_name in texts
        assert second_good_name in texts

    @allure.feature("购物车模块")
    @allure.story("修改购物车商品数量")
    @allure.title("修改购物车中指定商品数量成功")
    def test_05_update_goods_quantity(self,go_base,reset):
        #加入第一个商品至购物车前的数据库
        first_max_rec_id = self.db.get_cart_max_rec_id()['max_rec_id']
        log.info(f'第一次添加前的最大rec_id是{first_max_rec_id}')
        first_good_name = self.add_goods_by_search_index("耳机", 1,0)
        #根据名字在购物车页面查找该商品的数量
        original_quantity = self.page_cart.get_goods_quantity(first_good_name)
        log.info(f"原来{first_good_name}的数量是{original_quantity}")
        assert original_quantity == 1
        db_result = self.db.get_new_cart_goods_after_rec_id(goods_name=first_good_name,max_rec_id_before=first_max_rec_id)
        assert db_result is not None
        assert db_result["goods_name"] == first_good_name
        assert db_result["goods_number"] == original_quantity
        #修改购物车中的商品数量
        self.page_cart.update_goods_quantity(first_good_name,3)
        # 根据名字在购物车页面查找该商品的数量
        updated_quantity = self.page_cart.get_goods_quantity(first_good_name)
        log.info(f"修改后{first_good_name}的数量是{updated_quantity}")
        assert updated_quantity == 3
        #查询数据库
        db_result_1 = self.db.get_new_cart_goods_after_rec_id(goods_name=first_good_name,max_rec_id_before=first_max_rec_id)
        assert db_result_1 is not None
        assert db_result_1["goods_name"] == first_good_name
        assert db_result_1["goods_number"] == updated_quantity

    @allure.feature("购物车模块")
    @allure.story("删除购物车指定商品")
    @allure.title("删除购物车中指定商品成功")
    def test_06_delete_cart_goods(self,go_base,reset):
        first_max_rec_id = self.db.get_cart_max_rec_id()['max_rec_id']
        log.info(f'第一次添加前的最大rec_id是{first_max_rec_id}')
        #添加商品
        first_good_name = self.add_goods_by_search_index("耳机", 1,0)
        db_result = self.db.get_new_cart_goods_after_rec_id(goods_name=first_good_name,max_rec_id_before=first_max_rec_id)
        assert db_result is not None
        assert db_result["goods_name"] == first_good_name
        assert db_result["goods_number"] == 1
        # second_good_name = self.add_goods_by_search_index("耳机",1,1)
        #根据名字删除对应商品
        self.page_cart.delete_goods_by_name(first_good_name)
        cart_list = self.page_cart.get_cart_goods_names()
        log.info(f"删除该商品后的购物车商品列表是{cart_list}")
        assert first_good_name not in  cart_list
        db_result_1 = self.db.get_new_cart_goods_after_rec_id(goods_name=first_good_name,max_rec_id_before=first_max_rec_id)
        assert db_result_1 is  None

        # assert second_good_name in cart_list

    @allure.feature("购物车模块")
    @allure.story("清空购物车")
    @allure.title("清空购物车后购物车商品列表为空")
    def test_07_clear_cart(self,go_base,reset):
        max_rec_id = self.db.get_cart_max_rec_id()['max_rec_id'] or 0
        log.info(f'添加前的最大rec_id是{max_rec_id}')
        #添加多个商品
        first_good_name = self.add_goods_by_search_index("耳机", 1, 0)
        second_good_name = self.add_goods_by_search_index("耳机",1,1)
        previous_cart_list = self.page_cart.get_cart_goods_names()
        log.info(f"清空前购物车商品种类数量是{len(previous_cart_list)}")
        assert len(previous_cart_list) >= 2
        after_max_rec_id = self.db.get_cart_max_rec_id()['max_rec_id']
        assert after_max_rec_id > max_rec_id
        self.page_cart.clear_cart()
        #判断数据库的对应数据有无清除
        first_good_result = self.db.get_new_cart_goods_after_rec_id(goods_name=first_good_name,max_rec_id_before=max_rec_id)
        second_good_result = self.db.get_new_cart_goods_after_rec_id(goods_name=second_good_name,max_rec_id_before=max_rec_id)
        assert first_good_result is None
        assert second_good_result is None
        current_url = self.page_cart.go_cart_from_home()
        #确认进入购物车页面
        assert "flow.php" in current_url
        current_cart_list = self.page_cart.get_cart_goods_names()
        assert current_cart_list == []







