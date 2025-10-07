import pytest
import allure
from unit_tools.handle_data.yaml_handler import read_yaml
from unit_tools.apiutils_single import RequestsBase
from unit_tools.generate_id import m_id, c_id


@allure.feature(next(m_id) + '物流信息模块！→这是一个 @allure.feature ')
class TestLogisticsMode:

    @allure.story(next(c_id) + '物流信息')
    @pytest.mark.parametrize('base_info, testcase', read_yaml('./testcase/logisticsMode/getgetMaterial.yaml'))
    def test_get_material_info(self, base_info, testcase):
        allure.dynamic.title(testcase['case_name'])
        RequestsBase().execute_test_cases(base_info, testcase)

    @allure.story(next(c_id) + '货主下单')
    @pytest.mark.parametrize('base_info, testcase', read_yaml('./testcase/logisticsMode/createOrder.yaml'))
    def test_create_order(self, base_info, testcase):
        allure.dynamic.title(testcase['case_name'])
        RequestsBase().execute_test_cases(base_info, testcase)