"""
__repr__()：定制对象的可读表示。

print(obj) 和 repr(obj) 会优先调用 __repr__()；它应返回字符串，通常也要求尽量
包含足以重建或辨识对象的信息。本示例把 Student 显示成
“name:姓名,age:年龄”的形式。
"""


class Student:
    """保存姓名和年龄的简单学生模型。"""
    def __init__(self,name,age):
        """把姓名和年龄保存为实例属性。"""
        # 实例属性最终会存放在对象的 __dict__ 中。
        self.name = name
        self.age = age
    # 重写repr方法(方法必须返回字符串类型)
    def __repr__(self):
        """返回用于显示和调试的字符串表示。"""
        # 类的一般自我描述格式:类名[属性名=属性值,属性名=属性值]
        return f'name:{self.name},age:{self.age}'



stu_1 = Student('张三',18)
# python在print时调用了repr方法
print(stu_1)
print(stu_1.__repr__())
