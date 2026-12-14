"""
__new__() 与 __init__() 的调用顺序。

创建对象时，Python 先调用类方法 __new__() 生成实例；只有当 __new__ 返回的
对象确实属于该类时，才会继续调用 __init__() 完成初始化。

重写 __new__ 必须调用 object.__new__(cls)（或父类同类实现）并返回实例，
否则 __init__ 可能不会执行。
"""

class Student:
    """演示实例创建与初始化两个阶段。"""
    # 创建类的实例先是new方法创建，init方法是初始化实例


    def __new__(cls,*args,**kwargs):
        """分配并返回 Student 实例；cls 指向当前被实例化的类。"""
        print('__new__方法被调用')
        # 必须要返回一个实例对象才会调用init方法(调用其父类的new方法)
        return object.__new__(cls)


    def __init__(self):
        """实例创建成功后执行初始化；本例只打印调用信息。"""
        print('__init__方法被调用')



stu_1 = Student()
