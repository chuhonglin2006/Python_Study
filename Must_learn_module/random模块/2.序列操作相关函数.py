import random



# 随机选择单个元素
color = ['red','blue','green','yellow']
print(random.choice(color))


# 随机选择多个元素 k表示选择几个元素,默认1
# 有回放 选完一个元素后，把它放回去，再选下一个
color = ['red','blue','green','yellow']
print(random.choices(color,k=2))


# 随机选择多个元素 k表示选择几个元素,默认1
# 无回放 选完不归还，同一个元素只能选一次
color = ['red','blue','green','yellow']
print(random.sample(color,k=2))