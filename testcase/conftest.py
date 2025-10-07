import pytest
from unit_tools.log_util.recordlog import logs


@pytest.fixture(autouse=True)
def print_info():
    logs.info('---------------接口测试开始---------------')
    yield
    logs.info('---------------接口测试结束---------------')
