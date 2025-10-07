# 定义一个类--继承一下所有异常的父类
class AssertTypeError(Exception):

    def __init__(self, message='不支持该模块断言'):
        self.message = message
        super().__init__(self.message)