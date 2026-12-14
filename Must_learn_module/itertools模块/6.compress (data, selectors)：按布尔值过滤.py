import itertools


# 根据selectors中的布尔值过滤data中的元素，只保留对应位置为True的元素

data = [1,2,3,4,5,6]
selectors = [True,False,True,False,False,True]


print(list(itertools.compress(data,selectors)))

