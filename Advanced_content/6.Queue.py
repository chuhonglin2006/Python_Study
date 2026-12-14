"""
multiprocessing.Queue 基础演示。

Queue 是进程安全的 FIFO（先进先出）队列，可用于多个进程之间的数据传递。
本文件重点观察 empty() 的返回值，并展示创建一个不限制容量和一个最大容量为
5 的队列。

注意：empty()/full() 只反映调用瞬间的状态，在其他进程同时读写时不可作为可靠的
同步条件；需要阻塞和协调时应使用 put/get 自带的行为或额外同步原语。
"""

from multiprocessing import Queue
import time

# 不传 maxsize（或传 0）表示队列容量不设固定上限。
q_1 = Queue()

# 最多同时存放 5 个元素；队列满后 put() 默认会等待。
q_2 = Queue(5)

for index in range(10):
    print(index)
    # empty() 只是瞬时快照；当前循环只写入不读取，因此很快会变为 False。
    print(q_1.empty())
    q_1.put(index)
    time.sleep(0.5)
    print(q_1.get())


print("-"*50)


for index in range(10):
    print(index)
    q_2.put(index)
    time.sleep(0.5)
    print(q_2.full())
    print(q_2.get())
