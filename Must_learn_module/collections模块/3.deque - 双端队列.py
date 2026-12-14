from collections import deque

# 功能：双端队列,支持在两端高效地进行添加和删除操作

# 创建双端队列
d = deque([1,2,3])
print(d)


# 右端操作

d.append(4)
print(d)

num = d.pop()
print(num)
print(d)


# 左端操作
d.appendleft(0)
print(d)

num = d.popleft()
print(num)
print(d)


# 扩展队列
d.extend([4,5,6])
print(d)

d.extendleft([0,-1,-2])
print(d)