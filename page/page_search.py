from ecshop_project.base.page_base import BasePage
from selenium.webdriver.common.by import By
import time
class PageSearch(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        self.search_input = (By.ID, "keyword")
        self.select_text = (By.ID, "category")
        self.advanced_search_button = (By.LINK_TEXT, "高级搜索")
        self.search_button = (By.NAME, "imageField")
        self.good_items1 = (By.XPATH,"//div[@class='clearfix goodsBox']/div[1]/a")
        self.where = (By.ID,"ur_here")
        self.like = (By.CLASS_NAME,"padd")
        self.advance_keywords = (By.ID,"keywords")
        self.advance_select_category = (By.ID, "select")
        self.advanced_selelct_brand = (By.ID, "brand")
        self.min_price =(By.ID, "min_price")
        self.max_price =(By.ID, "max_price")
        self.selelct_goods_type = (By.NAME, "goods_type")
        self.outstock = (By.ID, "outstock")
        self.sum_goods = (By.XPATH, "//div[@class='pagebar']/span")
        self.advanced_search_btn = (By.NAME, "Submit")
        self.sum_goods_numbers = (By.XPATH, "//div[@class='pagebar']/span/b")
    def normal_search(self,category_text,keyword):
        if category_text is not None:
            self.select(self.select_text,category_text)
        self.input_text(self.search_input,keyword)
        self.click(self.search_button)

    def advanced_search(self,keyword,category_text,brand,goods_type,min_price,max_price,hide):
        self.click(self.advanced_search_button)
        self.wait_present(self.where)
        if keyword is not None:
            self.input_text(self.advance_keywords,keyword)

        if category_text is not None:
            self.select(self.advance_select_category,category_text)
        if brand is not None:
            self.select(self.advanced_selelct_brand,brand)
        if goods_type is not None:
            self.select(self.selelct_goods_type,goods_type)
        if hide is not None:
            self.click(self.outstock)
        if min_price is not None:
            self.input_text(self.min_price,min_price)
        if max_price is not None:
            self.input_text(self.max_price,max_price)
        self.click(self.advanced_search_btn)

    def select_first_good(self):
        self.wait_present(self.sum_goods)
        self.click(self.good_items1)
    def search_results(self):
        self.wait_present(self.like)
        text = self.find(self.where).text
        return text
    def search_no_results(self):
        self.wait_present(self.sum_goods)
        text = self.find(self.sum_goods).text
        return text

    def search_goods_numbers(self):
        self.wait_present(self.sum_goods_numbers)
        return int(self.find(self.sum_goods_numbers).text)





