import pytest
from ecshop_project.config import BASE_URL, LOGIN_URL, REGISTER_URL
from ecshop_project.tools import Tools


@pytest.fixture(scope="session")
def chrome_driver():
    d = Tools.get_driver()
    yield d
    Tools.driver_quit()
@pytest.fixture()
def reset(chrome_driver):
    chrome_driver.delete_all_cookies()
    yield chrome_driver
@pytest.fixture()
def go_base(chrome_driver,reset):
    chrome_driver.get(BASE_URL)
    yield chrome_driver

@pytest.fixture()
def go_login(chrome_driver,reset):
    chrome_driver.get(LOGIN_URL)
    yield chrome_driver

@pytest.fixture()
def go_register(chrome_driver,reset):
    chrome_driver.get(REGISTER_URL)
    yield chrome_driver