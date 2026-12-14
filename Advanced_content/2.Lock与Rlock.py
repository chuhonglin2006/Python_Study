"""
multiprocessing 进程锁示例。

Lock/RLock 用于协调多个进程对共享资源（这里是标准输出）的访问：
1. with lock: 自动完成 acquire() 和 release()，异常时也能释放锁；
2. 进程之间没有共享的普通 Python 内存，因此锁对象需要显式传给目标函数；
3. 示例把临界区扩展到了 sleep，目的是直观展示“同一时刻只允许一个进程输出”。

注意：真实业务中应尽量缩短临界区；长时间持锁会显著降低并发度。
"""

from multiprocessing import Process,RLock
import time


def speak(msg,lock):
    """持锁输出姓名；字符串后不换行，因此可能与其他输出连在一起。"""
    for index in range(10):
        with lock:
            print(f'我叫{msg}',end='')
            time.sleep(0.1)

def learn(lock):
    """与 speak() 竞争同一把锁，保证两个进程不会同时进入临界区。"""
    for index in range(10):
        with lock:
            print(f'我在学习如何打瓦')
            time.sleep(0.1)


if __name__ == '__main__':
    # RLock（可重入锁）也支持上下文管理；本例没有重复加锁，Lock 同样可以完成。
    lock = RLock()

    # 锁作为普通参数传入子进程；两个函数必须引用同一个锁才具有互斥意义。
    p1 = Process(target=speak,args=('陈志杰',lock))
    p2 = Process(target=learn,args=(lock,))

    p1.start()
    p2.start()
