# 定义生成模块id方法 def generate_module_id(): --让pytest根据生成模块id执行顺序
def generate_module_id():
    for i in range(1, 1000):
        module_id = 'M' + str(i).zfill(3) + '_'
        yield module_id


def generate_testcase_id():
    for i in range(1, 10000):
        case_id = 'C' + str(i).zfill(4) + '_'
        yield case_id


m_id = generate_module_id()
c_id = generate_testcase_id()