import time

import allure
import pytest
from sympy.integrals.meijerint_doc import category

from ecshop_project.script import log
from ecshop_project.tools import Tools,read_json
from ecshop_project.page.page_search import PageSearch

data1 = read_json("normal_search.json")
data2 = read_json("advanced_search.json")
class TestSearch:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.page_search = PageSearch(Tools.get_driver())

    @allure.feature("商品搜索模块")
    @allure.story("普通搜索")
    @pytest.mark.parametrize("category_text,keyword,expected", data1)
    def test_01_normal_search(self,reset,go_base, keyword, category_text,expected):
        self.page_search.normal_search(keyword=keyword,category_text=category_text)
        if expected is not None:
            self.page_search.select_first_good()
            result = self.page_search.search_results()
            log.info(f"商品信息是{result}")
            assert expected in result
        else:
            no_result = self.page_search.search_no_results()
            log.info(f"商品信息是{no_result}")
            assert "0 个记录" in no_result

    @allure.feature("商品搜索模块")
    @allure.story("高级搜索")
    @pytest.mark.parametrize("keyword,category_text,brand,goods_type,min_price,max_price,hide,expected", data2)
    def test_02_advanced_search(self,reset,go_base,keyword,category_text,brand,goods_type,min_price,max_price,hide,expected):
        self.page_search.advanced_search(keyword=keyword,category_text=category_text,brand=brand,goods_type=goods_type,min_price=min_price,max_price=max_price,hide=hide)
        if expected is not None:
            self.page_search.select_first_good()
            text = self.page_search.search_results()
            log.info(f"商品信息是{text}")
            assert expected in text
        else:
            text = self.page_search.search_no_results()
            log.info(f"商品信息是{text}")
            assert "0 个记录" in text