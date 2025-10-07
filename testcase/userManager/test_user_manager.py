import allure
import pytest

from unit_tools.apiutils_single import RequestsBase
from unit_tools.generate_id import m_id, c_id
from unit_tools.handle_data.yaml_handler import read_yaml


@allure.feature(next(m_id) + '系统管理')
class TestUserManager:
    """用户管理模块"""

    @allure.story(next(c_id) + '新增用户')
    @allure.description('这是系统模块里面的新增用户，要新增一个正常值校验')
    @pytest.mark.parametrize('base_info,testcase', read_yaml('./testcase/userManager/adduser.yaml'))
    def test_user_add(self, base_info, testcase):
        allure.dynamic.title(testcase['case_name'])
        RequestsBase().execute_test_cases(base_info, testcase)

    @allure.story(next(c_id) + '删除用户')
    @allure.issue(url='http://www.baidu.com')
    @pytest.mark.parametrize('base_info,testcase', read_yaml('./testcase/userManager/deleteUser.yaml'))
    def test_user_delete(self, base_info, testcase):
        allure.dynamic.title(testcase['case_name'])
        RequestsBase().execute_test_cases(base_info, testcase)

    @allure.story(next(c_id) + '查询用户')
    @allure.link(url='http://www.baidu.com')
    @pytest.mark.parametrize('base_info,testcase', read_yaml('./testcase/userManager/queryUser.yaml'))
    def test_user_query(self, base_info, testcase):
        allure.dynamic.title(testcase['case_name'])
        RequestsBase().execute_test_cases(base_info, testcase)

    @allure.story(next(c_id) + '修改用户')
    @pytest.mark.parametrize('base_info,testcase', read_yaml('./testcase/userManager/updateUser.yaml'))
    def test_user_update(self, base_info, testcase):
        allure.dynamic.title(testcase['case_name'])
        RequestsBase().execute_test_cases(base_info, testcase)