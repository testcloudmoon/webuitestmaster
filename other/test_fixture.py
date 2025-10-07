import pytest


@pytest.fixture(params=['App', 'Ios'], ids=['test01', 'test02'], name='test')
def setup(request):
    value = request.param
    return value


class TestFixture:

    def test_case_01(self, test):
        assert len(test) > 0
