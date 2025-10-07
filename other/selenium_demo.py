from selenium import webdriver
from time import sleep

driver = webdriver.Edge()
# driver = webdriver.Chrome()

# my_url = 'https://www.baidu.com/'
my_url = 'http://localhost:8088/ecshop/'

driver.get(my_url)
sleep(3)

driver.quit()