# 导包
from pageObject.flow_page.flow_page import FlowPage
from pageObject.flow_page.search_page import SearchPage
from time import sleep
import allure

@allure.feature('结算中心')
class TestFlow:

    @allure.story('购物车中没有商品下单场景。')
    def test_purchase_failure(self, login_driver):
        flow_page = FlowPage(login_driver)
        flow_page.flow_failed()
        assert flow_page.current_url == 'http://localhost:8088/ecshop/flow.php?step=checkout'
        sleep(3)

    @allure.story('成功提交商品订单。')
    def test_purchase_success(self, login_driver):
        search_page = SearchPage(login_driver)
        search_page.add_cart()
        flow_page = FlowPage(login_driver)
        flow_page.flow_success()
        assert flow_page.current_url == 'http://localhost:8088/ecshop/flow.php?step=done'
        sleep(3)