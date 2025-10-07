import pytest


class TestSkipTestCase:

    @pytest.mark.skip
    def test_skip_case_01(self):
        print('第一个测试用例')

    sum = 10

    # 第一个参数 condition 是表达式，第二个参数 reason 是 跳过执行说明
    @pytest.mark.skipif(condition=sum > 10, reason='不符合条件')
    def test_skip_case_02(self):
        print('第二个测试用例')

    def test_skip_case_03(self):
        print('第三个测试用例')

    @pytest.mark.xfail
    def test_xfail_case_01(self):
        a = 1
        b = 2
        assert a == b
