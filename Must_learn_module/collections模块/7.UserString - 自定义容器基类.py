from collections import UserDict


# 功能：用于创建自定义的字典、列表和字符串子类。

class Lower(UserDict):
    def __setitem__(self, key, value):
        """
        将传入的Key转换为小写
        """
        self.data[key.lower()] = value


c_1 = Lower()
c_1['NAME'] = 'Alice'
c_1['AGE'] = 18

print(c_1)
print(c_1['name'])