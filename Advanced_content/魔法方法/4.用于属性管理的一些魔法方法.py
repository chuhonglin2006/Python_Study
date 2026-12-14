"""
属性访问相关魔法方法综合演示。

__dir__():查看对象的方法和属性的名字
dir():对__dir__()方法返回值进行排序，并包装成列表
__dict__():是一个字典，具有以下特性:
1. 作用于类时，存储所有实例共享的变量和函数
2.对用于对象时，存储该对象所有的属性和值
3.一般用于动态读取和设置对象的属性
"""


class Student1:
    def __init__(self,name,age):
        self.name = name
        self.age = age

stu_1 = Student1('张三',18)
# 类的 __dict__只读，不可直接重写
print(f'Student.__dict__:{Student1.__dict__}')
print(f'stu_1.__dict__:{stu_1.__dict__}')
print('-'*400)
print(dir(Student1))
print(dir(stu_1))
print('-'*400)
print(stu_1.__dir__())





"""
__getattribute__(self,xxx):访问对象任意(不管是否存在)属性时被调用
__getattr__(self,xxx):访问对象xxx属性且属性不存在时被调用
__setattr__(self,xxx):对xxx属性赋值时调用
__delattr__(self,xxx):删除对象的xxx属性时调用
"""

class Student:
    """演示属性读取、赋值和删除时触发的特殊方法。"""
    def __init__(self, name, age):
        """尝试初始化属性；实际是否会保存取决于 __setattr__ 的实现。"""
        # 注意：下面的 __setattr__ 重写会影响这两次初始化赋值。
        self.name = name
        self.age = age

    def __getattribute__(self, item):
            """访问任意属性时最先调用；必须通过 super() 读取真实值以避免递归。"""
        # 不能在次返回属性的值不然会造成死循环
            try:
                return f'__getattribute__被调用:{super().__getattribute__(item)}'
            except AttributeError:
                return '属性不存在!'

    def __getattr__(self, item):
        """仅当正常属性查找抛出 AttributeError 时才会调用。"""
        # 当__getattribute__未处理AttributeError时py会调用重写的__getattr__
        return '属性不存在!'

    def __setattr__(self , key, value):
        """拦截每次属性赋值；示例故意对 name 只打印提示而不真正保存。"""
        # 可以对修改属性做一些限制(初始化时也会调用)
        if key == 'name':
            print('name不可以修改!')

    def __delattr__(self, item):
        """拦截删除属性的操作；示例只打印提示而不真正执行删除。"""
        print('删除成功!')

stu_2 = Student('张三',18)


# 访问存在属性
print(stu_2.age)
# 访问不存在属性
print(stu_2.sex)
# 修改属性
stu_2.name = '李四'
# 删除属性
del stu_2.age
