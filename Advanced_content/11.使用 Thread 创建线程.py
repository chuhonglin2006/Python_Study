"""
使用 threading.Thread 创建线程。

线程共享同一进程内的内存空间，因此同一把锁可以直接传给多个函数。
本文件创建两个目标函数并通过 RLock 保护 print()，让两段文本不会在同一时刻
进入输出临界区。time.sleep() 位于锁外，两个线程仍可并发休眠。
"""

from threading import Thread,RLock
import time


def speak_1(msg,lock):
    """线程 1 的任务：循环输出姓名，每轮短暂休眠。"""
    for index in range(1,11):
        with lock:
            print(f'我叫{msg}')
        time.sleep(1)


def speak_2(msg,lock):
    """线程 2 的任务：与线程 1 竞争同一把锁。"""
    for index in range(1,11):
        with lock:
            print(f'我喜欢{msg}')
        time.sleep(1)



if __name__ == '__main__':
    # 线程之间共享内存，锁对象无需序列化即可直接作为参数传递。
    lock = RLock()
    t1 = Thread(target=speak_1,args=('陈志杰',lock))
    t2 = Thread(target=speak_2,args=('玩洛克王国',lock))
    # start() 让线程进入就绪队列；具体打印顺序由调度器决定。
    t1.start()
    t2.start()
