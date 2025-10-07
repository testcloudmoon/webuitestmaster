# 导包
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

# 实例化浏览器
driver = webdriver.Edge()
# 网址
my_url = 'https://www.leafground.com/frame.xhtml'
# 打开网页
driver.get(my_url)
# 窗口最大化
driver.maximize_window()

# 通过索引的方式切换到第一个iframe
driver.switch_to.frame(0)

# 在定位iframe内嵌框架里面的元素
driver.find_element(By.XPATH, '//*[@id="Click"]').click()

# 切换到父窗口（退出内嵌框架）
driver.switch_to.default_content()

# 等待3秒
sleep(3)
# 关闭实例化浏览器
driver.quit()
