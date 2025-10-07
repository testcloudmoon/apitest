import allure
import pytest

from unit_tools.apiutils import RequestsBase
from unit_tools.generate_id import m_id, c_id
from unit_tools.handle_data.yaml_handler import read_yaml


@allure.feature(next(m_id) + '电子商务管理系统订单支付业务场景')
class TestProductBusiness:

    @pytest.mark.parametrize('api_info', read_yaml('./testcase/businessScenario/productBusiness.yaml'))
    @allure.story(next(c_id) + '商品下单支付流程')
    def test_product_business_scenario(self, api_info):
        allure.dynamic.title(api_info['baseInfo']['api_name'])
        RequestsBase().execute_test_cases(api_info)