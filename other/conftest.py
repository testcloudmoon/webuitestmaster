import pytest
from util_tools.logs_util.recordlog import logs

@pytest.fixture(scope='module', autouse=True)
def setup():
    logs.info('前置操作，初始化浏览器对象----other测试用例开始执行----')
    yield
    logs.info('后置操作，关闭浏览器对象----other测试用例执行完毕----')
