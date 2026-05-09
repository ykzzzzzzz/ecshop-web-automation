import os
import pytest

pytest.main(["-q", "--alluredir=./report/tmp"])
os.system("allure serve ./report/tmp")