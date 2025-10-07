# 导包
from selenium.webdriver.common.by import By
from util_tools.basePage import BasePage
from time import sleep
import allure

class LabelPage(BasePage):
    url = 'https://www.leafground.com/window.xhtml'
    click_button = (By.XPATH, '//*[@id="j_idt88:new"]/span')
    email_address = (By.ID, 'email')
    message = (By.ID, 'message')
    label_new_url = 'https://www.leafground.com/dashboard.xhtml'

    def open_new_table_operate(self):
        self.open_url(self.url)
        allure.attach(self.url, '打开测试页面', attachment_type=allure.attachment_type.TEXT)
        self.click(self.click_button)
        self.switch_to_new_tab()
        allure.attach('切换新的标签页', '打开新的标签页', attachment_type=allure.attachment_type.TEXT)
        self.send_keys(self.email_address, '123456@qq.com')
        self.send_keys(self.message, 'selenium窗口句柄切换')
        sleep(3)
        allure.attach(self.screenshots_png(), '邮箱地址和内容输入截屏', attachment_type=allure.attachment_type.PNG)