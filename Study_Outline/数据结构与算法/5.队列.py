"""
队列是一种先进先出的结构，像排买票
使用collections.deque的(append/popleft)实现队列
双端队列头尾操作都是O(1)
"""
from collections import deque

queue = deque()

queue.append(1)
queue.append(2) # 入队
queue.append(3)
print(queue)

num = queue.popleft() # 先进先出,O(1)
print(num)
print(queue)