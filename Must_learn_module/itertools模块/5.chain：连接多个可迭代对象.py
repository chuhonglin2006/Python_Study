import itertools


# 将多个可迭代对象按顺序连接成一个迭代器。比列表拼接+高效得多，因为它不会创建中间列表。



a = [1,2,3]
b = ['a','b','c']
c = (True,False)
d = [[1,2],[3,4],[5,6]]



# 连接多个对象
print(list(itertools.chain(a,b,c)))

# 连接嵌套可迭代对象
print(list(itertools.chain.from_iterable(d)))