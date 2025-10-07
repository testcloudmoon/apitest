# 引入封装的统一操作方法
from unit_tools.apiutils_single import RequestsBase
# 导入yaml文件读取方法
from unit_tools.handle_data.yaml_handler import read_yaml
from unit_tools.generate_id import m_id, c_id
import pytest
import allure


@allure.feature(next(m_id) + '商品管理模块！→这是一个 @allure.feature ')
class TestProductManager:
    @allure.story(next(c_id) + '商品列表')
    @pytest.mark.parametrize('base_info, testcase', read_yaml('./testcase/productManager/getProductList.yaml'))
    def test_get_product_list(self, base_info, testcase):
        allure.dynamic.title(testcase['case_name'])
        RequestsBase().execute_test_cases(base_info, testcase)

    @allure.story(next(c_id) + '商品详情')
    @pytest.mark.parametrize('base_info, testcase', read_yaml('./testcase/productManager/getProductDetails.yaml'))
    def test_get_product_details(self, base_info, testcase):
        allure.dynamic.title(testcase['case_name'])
        RequestsBase().execute_test_cases(base_info, testcase)