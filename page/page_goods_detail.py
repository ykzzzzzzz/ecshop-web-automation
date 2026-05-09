from selenium.webdriver.common.by import By
from ecshop_project.base.page_base import BasePage


class PageGoodsDetail(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        self.ur_here = (By.ID,"ur_here")
        self.good_items1 = (By.XPATH, "//div[@class='clearfix goodsBox']/div[1]/a")
        self.good_items1_name = (By.XPATH, "//div[@class='clearfix goodsBox']/div[1]/p")
        self.sum_goods = (By.XPATH, "//div[@class='pagebar']/span")
        self.like = (By.CSS_SELECTOR, ".padd")
        self.good_name = (By.XPATH, "//form[@name='ECS_FORMBUY']/div/p")
        self.good_name_href =(By.XPATH, "//div[@class='clearfix goodsBox']/div[1]/p/a")
        self.every_good_item = (By.XPATH, '//*[@id="compareForm"]/div/div/div')
        self.every_good_item_href =(By.XPATH, './p/a')
    # def get_first_good_name(self):
    #     self.wait_present(self.sum_goods)
    #     return self.find(self.good_items1_name).text
    #
    # def get_detail_good_name_where(self):
    #     self.wait_present(self.like)
    #     return self.find(self.ur_here).text
    #
    def goods_detail(self):
        self.wait_present(self.sum_goods)
        good_items1_name_href = self.find(self.good_name_href).get_attribute("href")
        self.click(self.good_items1)
        self.wait_present(self.like)
        current_url = self.get_current_url()
        detail_good_name = self.find(self.good_name).text
        return {
    "href": good_items1_name_href,
    "current_url": current_url,
    "detail_name": detail_good_name
}

    def choose_goods_href_by_index(self, index):
        items = self.find_elements(self.every_good_item)
        href = items[index].find_element(*self.every_good_item_href).get_attribute("href")
        items[index].find_element(*self.every_good_item_href).click()
        self.wait_present(self.like)
        #进入商品详情页
        current_url = self.get_current_url()
        detail_good_name = self.find(self.good_name).text
        return {"href": href, "current_url": current_url,"detail_good_name":detail_good_name}


