import itertools

# 生成一个从start开始，以step为步长的无限等差数列。比range更灵活，支持浮点步长和任意起始值。

# 基础用法(从0开始步长为1)
counter_1 = itertools.count()
print(next(counter_1))
print(next(counter_1))
print(next(counter_1))

print('-'*50)

# 自定义起始值和步长
counter_2 = itertools.count(10,2)
print(next(counter_2))
print(next(counter_2))
print(next(counter_2))

print('-'*50)

# 浮点数步长
float_conter = itertools.count(0,0.1)
print(next(float_conter))
print(next(float_conter))
print(next(float_conter))