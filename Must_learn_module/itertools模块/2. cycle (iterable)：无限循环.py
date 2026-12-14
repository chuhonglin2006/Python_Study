import itertools

# 无限重复遍历一个可迭代对象的所有元素。非常适合轮询调度、循环播放等场景


color = itertools.cycle(['red','green','yellow','blue'])
for index in range(8):
    print(next(color))




