import pytest
from faker import Faker
import os
PATH = os.path.dirname(__file__)
CHROMEDRIVER_PATH = r"C:\Users\18450\.wdm\drivers\chromedriver\win64\146.0.7680.165\chromedriver-win32/chromedriver.exe"
BASE_URL = "http://localhost/ecshop/"
LOGIN_URL = "http://localhost/ecshop/user.php"
BACK_URL = "http://localhost/ecshop/admin/"
REGISTER_URL = "http://localhost/ecshop/user.php?act=register"
fake = Faker("zh_CN")

@pytest.fixture()
def phone1():
    return fake.msisdn()[:11]
@pytest.fixture()
def phone2():
    return fake.msisdn()[:11]
@pytest.fixture()
def phone3():
    return fake.msisdn()[:11]
@pytest.fixture()
def phone4():
    return fake.msisdn()[:11]

DB_HOST = "localhost"
DB_PORT = 3306
DB_USER = "root"
DB_PASSWORD = ""
DB_NAME = "ecshop"
DB_CHARSET = "utf8"
