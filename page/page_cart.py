from ecshop_project.base.page_base import BasePage
from selenium.webdriver.common.by import By

from ecshop_project.config import BASE_URL


class PageCart(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        self.add_cart_btn = (By.XPATH,"//li[@class='padd']/a")
        self.row_locator = (By.XPATH, "//form[@name='formCart']//tr[td[1]/a[2]]")
        self.name_locator =(By.XPATH,"./td[1]/a[2]")
        self.cart = (By.XPATH,"//div[@class='cart']/a")
        self.quantity = (By.XPATH,"./td[5]/input")
        self.renew_cart_btn = (By.XPATH,"//input[@value='更新购物车']")
        self.return_cart = (By.LINK_TEXT,"返回购物车")
        self.go_checkout_btn = (By.XPATH,"//img[@alt='checkout']/..")
        self.quantity_of_goods = (By.ID,"number")
        self.delete_good = (By.LINK_TEXT,"删除")
        self.delete_all_cart = (By.XPATH,"//input[@value='清空购物车']")
    def add_cart(self,target_name,quantity):
        self.input_text(self.quantity_of_goods,str(quantity))
        self.click(self.add_cart_btn)
        self.wait_url_contains("cart")
        row = self.find_row_by_name(rows_locator=self.row_locator, name_locator=self.name_locator,target_name=target_name)
        name = row.find_element(*self.name_locator).text
        return name
        #购物车页面

    def go_cart_from_home(self):
        self.click(self.cart)
        self.get_current_url()
        return self.driver.current_url

    def get_cart_goods_names(self):
        items = self.find_elements_no_wait(self.row_locator)
        if len(items) == 0:
            return []
        else:
            return self.get_child_texts_from_items(self.row_locator,self.name_locator)

    def update_goods_quantity(self, goods_name, quantity):
        item = self.find_row_by_name(self.row_locator,self.name_locator,goods_name)
        quantity_locator = item.find_element(*self.quantity)
        self.input_element_text(quantity_locator,quantity)
        #更新并返回购物车
        self.click(self.renew_cart_btn)
        self.wait_and_click(self.return_cart)
        self.wait_present(self.go_checkout_btn)
        #返回到购物车页面

    def get_goods_quantity(self, goods_name):
        item = self.find_row_by_name(self.row_locator,self.name_locator,goods_name)
        return int(item.find_element(*self.quantity).get_attribute("value"))

    def delete_goods_by_name(self, goods_name):
        #购物车页面
        item = self.find_row_by_name(self.row_locator,self.name_locator,goods_name)
        item.find_element(*self.delete_good).click()
        self.accept_alert()
        #购物车页面
    def clear_cart(self):
        #购物车页面
        self.click(self.delete_all_cart)
        self.wait_url_to(BASE_URL)
        # 回到主页base_url
    def go_checkout(self):
            # 购物车页面
        self.click(self.go_checkout_btn)
            # 未确认跳转






