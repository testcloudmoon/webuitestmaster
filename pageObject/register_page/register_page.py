from selenium.webdriver.common.by import By
from util_tools.basePage import BasePage
import allure

class RegisterPage(BasePage):
    url = '/user.php?act=register'
    username = (By.NAME, 'username')
    email = (By.NAME, 'email')
    password = (By.NAME, 'password')
    confirm_password = (By.ID, 'conform_password')
    msn = (By.NAME, 'extend_field1')
    qq = (By.NAME, 'extend_field2')
    office_phone = (By.NAME, 'extend_field3')
    family_phone = (By.NAME, 'extend_field4')
    phone = (By.NAME, 'extend_field5')
    select = (By.NAME, 'sel_question')
    password_answer = (By.NAME, 'passwd_answer')
    submit_button = (By.NAME, 'Submit')
    assert_result = (By.XPATH, '/html/body/div[7]/div[2]/div/div/div/font')
    assert_user_exist = (By.XPATH, '//*[@id="username_notice"]')
    skip_login_button = (By.PARTIAL_LINK_TEXT, '我要登录')
    skip_login_button1 = (By.LINK_TEXT, '我已有账号，我要登录')

    def click_register(self, username, email, password, confirm_password, msn, qq, office_phone, family_phone, phone,
                       password_answer):
        self.open_url(self.url)
        allure.attach(self.url, '打开注册测试页面', attachment_type=allure.attachment_type.TEXT)
        self.send_keys(self.username, username)
        self.send_keys(self.email, email)
        self.send_keys(self.password, password)
        self.send_keys(self.confirm_password, confirm_password)
        self.send_keys(self.msn, msn)
        self.send_keys(self.qq, qq)
        self.send_keys(self.office_phone, office_phone)
        self.send_keys(self.family_phone, family_phone)
        self.send_keys(self.phone, phone)
        self.selects(self.select, 3)
        self.send_keys(self.password_answer, password_answer)
        self.click(self.submit_button)
        allure.attach(self.screenshots_png(), '注册页面截屏', attachment_type=allure.attachment_type.PNG)

    def skip_login_page(self):
        self.open_url(self.url)
        self.click(self.skip_login_button)