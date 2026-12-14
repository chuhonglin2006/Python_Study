import math

# 取绝对值
print(math.fabs(-1))

# 取模运算
print(math.fmod(7,3))

# 分离小数与整数部分
print(math.modf(3.14159))

# 复制符号
print(math.copysign(1,-1))

# 向上取整
print(math.ceil(1.1))

# 向下取整、
print(math.floor(1.9))

# 截断取整
print(math.trunc(1.9))
print(math.trunc(1.1))

# 四舍五入到n位小数
print(round(2.55,1))

# 乘积计算
print(math.prod([1,2,3,4],start=1))