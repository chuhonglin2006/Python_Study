from collections import namedtuple


# 功能：创建一个带字段名的元组子类，让元组的每个位置都有明确的含义，提高代码的可读性。


# 创建命名元组类
point = namedtuple('point',['x','y'])

# 创建实例
p = point(1,2)
print(p)

# 通过字段名访问
print(p.x,p.y)

# 索引访问
print(p[0],p[1])

# 解包
x,y = p
print(x,y)

