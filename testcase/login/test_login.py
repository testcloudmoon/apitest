# 导包--引入pytest模块框架
import allure
import pytest
from unit_tools.handle_data.yaml_handler import read_yaml
from unit_tools.apiutils_single import RequestsBase
from unit_tools.generate_id import m_id, c_id

@allure.feature(next(m_id) + '登录模块！→这是一个 @allure.feature ')

class TestLogin:
    """登录模块"""

    @allure.story(next(c_id) + '登录成功！--这是一个 @allure.story ')
    @allure.title('正常的用户登录操作！--这是一个 @allure.title ')
    @allure.description('这是一个描述--这是登录模块里面的一个正常用户登录成功操作！--这是一个 @allure.description ')
    @allure.issue(url='https://www.hao123.com/，--这是一个 @allure.issue')
    @allure.link(url='https://www.baidu.com/，--这是一个 @allure.link')
    @pytest.mark.parametrize('base_info, testcase', read_yaml('./testcase/login/login.yaml'))
    def test_login_module(self, base_info, testcase):
        allure.attach('登录用户成功了！', '标题名称', attachment_type=allure.attachment_type.TEXT)
        allure.dynamic.title(testcase['case_name'])
        RequestsBase().execute_test_cases(base_info, testcase)