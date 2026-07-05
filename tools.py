from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from .config import CHROMEDRIVER_PATH, PATH
import os
from logging import handlers
import json
import logging
class Tools:
    driver = None
    @classmethod
    def get_driver(cls):
        if cls.driver is None:
            cls.driver = webdriver.Chrome(service=Service(
                CHROMEDRIVER_PATH))
            cls.driver.maximize_window()
        return cls.driver
    @classmethod
    def driver_quit(cls):
        if cls.driver is not None:
            cls.driver.quit()
            cls.driver = None
def read_json(file_name):
    data = []
    file_path = os.path.join(PATH,"data", file_name)
    with open(file_path,mode="r",encoding='utf-8') as f:
        tmp = json.load(f)
        for i in tmp:
            a = tuple(i.values())
            data.append(a)
    return data

class GetLog:
    __log =None

    @classmethod
    def get_log(cls):
        if cls.__log is None:
            cls.__log = logging.getLogger()
            cls.__log.setLevel(logging.INFO)
            filename = PATH + '/log/' +'web.log'
            tf = logging.handlers.TimedRotatingFileHandler(filename=filename,
                                                           when='midnight',
                                                           interval=1,
                                                           backupCount=3,
                                                           encoding='utf-8')
            fmt ="%(asctime)s %(levelname)s [ %(filename)s  %(funcName)s : %(lineno)d]- %(message)s"
            fm = logging.Formatter(fmt)
            tf.setFormatter(fm)
            cls.__log.addHandler(tf)
        return cls.__log

def yk_name():
    name = "this is a test branch"
    return name
