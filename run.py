import pytest
# import os
# 引入调用python中里面的模块 shutil
import shutil

if __name__ == '__main__':
    pytest.main()
    # 使用 shutil.copy 方法手动复制--第一个参数是要复制的文件（相对路径 ./environment.xml）--第二个参数是要复制到哪里去的目录
    shutil.copy('./environment.xml', './report/temp')
    # 自动打开浏览器报告
    # os.system('allure serve ./report/temp')