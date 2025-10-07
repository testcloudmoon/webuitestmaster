from pageObject.other.label_page import LabelPage
import allure

@allure.epic('测试浏览器打开新标签页')
class TestLabelPage:

    @allure.story('能够成功在新标签继续操作。')
    def test_open_new_label(self, not_login_driver):
        label_page = LabelPage(not_login_driver)
        label_page.open_new_table_operate()