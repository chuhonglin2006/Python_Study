"""
装饰器（decorator）示例。

装饰器是在不修改原函数源码、不改变原函数调用方式的前提下，为函数外包一层
附加逻辑。本文件用计时器演示两种完全等价的写法：
1. work = func_1(work)：手动把原函数传给装饰器；
2. @func_1：语法糖，导入或定义函数时自动完成同样的替换。

关键点：func_1 返回内层函数 func_2；调用 work() 实际执行的是 func_2，
而原函数 func 通过闭包被 func_2 保存和调用。
"""

import time


'''
装饰器是为一段函数添加新的功能
1.不能改函数的代码
2.不能改变函数的调用方式
'''

# 一般写法
def work():
    """示例业务函数：模拟耗时 2 秒的工作。"""
    print('work开始')
    time.sleep(2)
    print('work结束')

def func_1(func):
    """接收原函数，返回一个带计时功能的新函数。"""
    def func_2():
        """装饰后的入口：记录开始/结束时间，并在中间调用原函数。"""
        print('func_2开始工作')
        start_time = time.time()
        func()
        print('func_2结束')
        end_time = time.time()
        print(f'耗时:{end_time - start_time}')
    return func_2  # 返回函数对象，而不是 func_2() 的调用结果。

work = func_1(work)  # 手工装饰：右侧返回新函数，再重新绑定到原函数名。
work()

# 语法糖(在要被装饰的函数上@装饰函数)
def func_1(func):
    """第二个同功能装饰器，用来和 @func_1 的语法糖写法对照。"""
    def func_2():
        """@func_1 实际替换后的函数入口，负责计时并调用原 work。"""
        print('func_2开始工作')
        start_time = time.time()
        func()
        print('func_2结束')
        end_time = time.time()
        print(f'耗时:{end_time - start_time}')
    return func_2

@func_1
def work():
    """被装饰的业务函数；调用 work() 时实际进入 func_2。"""
    print('work开始')
    time.sleep(2)
    print('work结束')

work()
