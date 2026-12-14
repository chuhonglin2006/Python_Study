import itertools


# 跳过所有满足predicate条件的元素，直到遇到第一个不满足条件的元素，之后保留所有元素。

print(list(itertools.dropwhile(lambda x:x < 3,[1,2,3,4,5])))



# 与dropwhile相反，保留所有满足predicate条件的元素，直到遇到第一个不满足条件的元素，之后丢弃所有元素

print(list(itertools.takewhile(lambda x: x < 3, [1,2,3,4,5])))