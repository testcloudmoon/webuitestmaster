import pytest

# class TestLogin:
class TestClass:

    def test_case_01(self):
        print("pytest主函数模式")
        assert 1 + 1 == 2

    def test_case_02(self):
        print("pytest命令行模式")
        assert 1 + 3 == 4


if __name__ == '__main__':
    pytest.main(['-v', '-s'])