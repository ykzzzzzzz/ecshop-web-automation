from asyncio import timeout

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from ecshop_project.tools import GetLog
from selenium.webdriver.support.wait import WebDriverWait
import os
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from ecshop_project.config import PATH, BASE_URL


class BasePage:
    def __init__(self,driver,timeout=10):
        self.default_timeout = timeout
        self.driver = driver

    def find(self, locator):
        try:
            return WebDriverWait(self.driver, self.default_timeout).until(
                EC.visibility_of_element_located(locator)
            )

        except Exception as e:
            GetLog.get_log().error(f"元素查找超时{locator},错误详情{e}")
            raise Exception("查找失败")

    def click(self, locator):
        try:
            WebDriverWait(self.driver, self.default_timeout).until(
                EC.element_to_be_clickable(locator)
            ).click()

        except Exception as e:
            raise Exception("点击失败")

    def input_text(self, locator, text):
        try:
            element = WebDriverWait(self.driver, self.default_timeout).until(
                EC.visibility_of_element_located(locator)
            )
            element.clear()
            element.send_keys(Keys.CONTROL, "a")
            element.send_keys(str(text))
        except Exception as e:
            raise Exception("输入失败")

    def get_shot(self, file_name):
        try:
            file_path = os.path.join(PATH, 'img', file_name)
            # file_path =os.path.join(r"C:\Users\18450\Desktop\pycharm\selenium_project1\img", file_name)
            self.driver.get_screenshot_as_file(file_path)
        except Exception as e:
            raise Exception("截图失败")

    def accept_alert(self, timeout=None):
        t = timeout or self.default_timeout
        alert = WebDriverWait(self.driver, t).until(EC.alert_is_present())
        text = alert.text
        alert.accept()
        return text

    def wait_present(self, locator, timeout=None):
        t = timeout or self.default_timeout
        return WebDriverWait(self.driver, t).until(EC.presence_of_element_located(locator))

    def wait_gone(self, locator, timeout=None):
        t = timeout or self.default_timeout
        WebDriverWait(self.driver, t).until(EC.invisibility_of_element_located(locator))

    def switch_to_frame(self, locator):
        try:
            ele_frame = self.find(locator)
            self.driver.switch_to.frame(ele_frame)
        except Exception as e:
            raise Exception("转移frame失败")

    def wait_clickable(self, locator, timeout=None):
        t = timeout or self.default_timeout
        return WebDriverWait(self.driver, t).until(EC.element_to_be_clickable(locator))

    def switch_to_default_content(self):
        try:
            self.driver.switch_to.default_content()
        except Exception as e:
            raise Exception("退出frame失败")

    def switch_to_handle(self, handles):
        try:
            WebDriverWait(self.driver, self.default_timeout).until(lambda x: len(x.window_handles) > 1)
            self.driver.switch_to.window(self.driver.window_handles[handles])
        except Exception as e:
            raise Exception("切换页面失败")

    def switch_to_new_window(self, click_element):
        old_handles = self.driver.window_handles

        click_element.click()

        WebDriverWait(self.driver, self.default_timeout).until(
            lambda d: len(d.window_handles) > len(old_handles)
        )

        for h in self.driver.window_handles:
            if h not in old_handles:
                self.driver.switch_to.window(h)
                break

    def wait_for_text_update(self, locator, expected, timeout=None):
        t = timeout or self.default_timeout
        return WebDriverWait(self.driver, t).until(
            lambda d: d.find_element(*locator).text == expected
        )

    def select(self, locator, text):
        select_ele = self.find(locator)
        Select(select_ele).select_by_visible_text(text)

    def wait_stale(self, element, timeout=None):
        t = timeout or self.default_timeout
        return WebDriverWait(self.driver, t).until(
            EC.staleness_of(element)
        )
    def wait_url_contains(self, text, timeout=None):
        t = timeout or self.default_timeout
        WebDriverWait(self.driver, t).until(
            lambda d: text in d.current_url
        )
    def wait_url_to(self, url,timeout=None):
        t = timeout or self.default_timeout
        WebDriverWait(self.driver, t).until(
            lambda d: d.current_url == url
        )

    def find_elements(self, locator, timeout=None):
        t = timeout or self.default_timeout
        try:
            WebDriverWait(self.driver, t).until(
                EC.presence_of_element_located(locator)
            )
            return self.driver.find_elements(*locator)
        except Exception as e:
            GetLog.get_log().error(f"元素查找超时{locator},错误详情{e}")
            raise Exception("查找失败")

    def find_elements_no_wait(self, locator):
        return self.driver.find_elements(*locator)

    def find_row_by_name(self, rows_locator, name_locator,target_name):
        items = self.find_elements(rows_locator)
        for item in items:
            name = item.find_element(*name_locator).text
            if name == target_name:
                return item
        raise Exception(f"未找到目标名称: {target_name}")


    def get_current_url(self):
        return self.driver.current_url

    def open_base_url(self):
        self.driver.get(BASE_URL)
    def get_child_texts_from_items(self, items_locator, child_locator):
        texts = []
        items = self.find_elements(items_locator)
        for item in items:
            texts.append(item.find_element(*child_locator).text)
        return texts

    def input_element_text(self, element, text):
        element.clear()
        element.send_keys(str(text))

    def wait_and_click(self, locator, timeout=None):
        t = timeout or self.default_timeout
        WebDriverWait(self.driver, t).until(EC.presence_of_element_located(locator))
        self.click(locator)
    def this_is_a_test_method(self):
        print("This is a test method in BasePage.")



