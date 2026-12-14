import sys

# 垃圾回收控制

'''
Python 自动垃圾回收靠的就是这个：
当引用计数变成 0，对象立刻被删除，内存回收。
sys.getrefcount(对象) 就是查看这个对象当前被引用了多少次。
'''

a = []
print("a的引用计数:", sys.getrefcount(a))  # 2

b = a
print("a的引用计数:", sys.getrefcount(a))  # 3

c = [a]
print("a的引用计数:", sys.getrefcount(a))  # 4

del b
print("a的引用计数:", sys.getrefcount(a))  # 3

del c
print("a的引用计数:", sys.getrefcount(a))  # 2