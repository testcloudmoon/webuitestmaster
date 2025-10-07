import pytest
from selenium.webdriver.common.by import By
from time import sleep
from pageObject.login_page.login_page import LoginPage
from util_tools.handle_data.operateJson import read_json
import allure
# from util_tools.handle_data.readYaml import read_yaml
# from util_tools.handle_data.operateExcel import ExcelDataReader

@allure.epic('这是一个@allure.epic，测试登录功能模块')
@allure.feature('这是一个@allure.feature，登录模块')
class TestLogin:

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description('这是一个@allure.description，测试用例的描述信息，这是测试登录成功。')
    @allure.link(url='http://www.baidu.com', name='百度一下，这是一个@allure.link')
    @allure.title('这是一个@allure.title，登录成功的测试用例')
    @allure.story('用户登录成功的测试用例，this is a @allure.story')
    @pytest.mark.parametrize('data', read_json('./data/login_success.json'))
    def test_login_success(self, not_login_driver, data):
        username, password = data
        login_page = LoginPage(not_login_driver)
        login_page.login(username, password)
        allure.attach('这是一个@allure.attach', name='截图', attachment_type=allure.attachment_type.TEXT)
        login_page.assert_is_element_present(login_page.assert_result)
        sleep(2)

    @allure.title('这是一个@allure.title，登录失败的场景')
    @allure.story('登录失败，this is a @allure.story')
    @pytest.mark.parametrize('data', read_json('./data/login_failed.json'))
    def test_login_failed(self, not_login_driver, data):
        username, password = data
        login_page = LoginPage(not_login_driver)
        login_page.login(username, password)
        login_page.assert_title('系统提示')
        sleep(2)