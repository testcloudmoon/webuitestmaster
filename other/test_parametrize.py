import pytest


class TestParams:

    @pytest.mark.parametrize("params", ['python', 'java', 'C#'])
    def test_params_01(self, params):
        print(params)

    @pytest.mark.parametrize("username,password", [("test01", "qwe123"), ("test02", "qwe456"), ("test03", "qwe789")])
    def test_login_case(self, username, password):
        print(f"用户名：{username},密码：{password}")

    @pytest.mark.parametrize("usernames,passwords,address",
                             {("test001", "qwe0123", "BJ"), ("test002", "qwe0456", "SH"), ("test003", "qwe0789", "SZ")})
    def test_login_case_02(self, usernames, passwords, address):
        print(f"用户名：{usernames},密码：{passwords},地址：{address}")

    @pytest.mark.parametrize("user_name", {"test0001": "qwe00123", "test0002": "qwe00456"})
    def test_login_case_03(self, user_name):
        print(f"用户名：{user_name}")
