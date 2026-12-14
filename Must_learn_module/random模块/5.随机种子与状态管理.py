import random


# 设置随机种子
# 功能：初始化伪随机数生成器的种子
# 相同的种子会生成完全相同的随机序列，用于结果复现


# 设置随机种子为40
random.seed(40)
print(random.randint(1,10))


# 再次设置随机种子为40
random.seed(40)
print(random.randint(1,10))


# 设置随机种子为10
random.seed(10)
print(random.randint(1,10))


print('-'*50)


# 保存和恢复生成器状态
# 功能：获取和恢复伪随机数生成器的内部状态

# 保存当前状态
state = random.getstate()

# 生成一个随机数
print(random.randint(1,100))

# 恢复到之前状态
random.setstate(state)

# 再次生成随机数
print(random.randint(1,100))