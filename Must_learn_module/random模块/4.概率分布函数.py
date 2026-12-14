import random


# 正态分布
# 功能：生成符合正态分布的随机浮点数

# 生成10个均值为5,标准差为2的正态分布随机数
for index in range(10):
    print(random.gauss(5,2))


print('-'*50)


# 指数分布
# 功能：生成符合指数分布的随机浮点数

# 生成均值为5的指数分布随机数 (lambd = 1 / 5 = 0.2)
print(random.expovariate(0.2))