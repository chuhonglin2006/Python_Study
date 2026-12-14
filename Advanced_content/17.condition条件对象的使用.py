"""
threading.Condition 条件变量示例。

Condition 在锁的基础上增加了 wait()/notify()，适合多个线程按约定轮流执行。
调用 wait() 后，当前线程会释放锁并进入等待；其他线程调用 notify() 后，等待者
会被唤醒并重新竞争锁。

本文件用两名“对话者”交替输出。由于示例需要双方在同一把 Condition 锁下协作，
务必保证每个唤醒/等待序列前后锁的状态一致。
"""

import threading
import time

'''
condition适合多个线程轮流执行的场景
'''

# 创建一个condition对象
cond = threading.Condition()

class Czj(threading.Thread):
    """第一位说话者：每输出一段就通知对方，然后等待对方回应。"""
    def __init__(self,cond1,name):
        """初始化具名线程，并保存两个线程共享的 Condition。"""
        super().__init__(name = name)
        self.cond = cond1

    def run(self):
        """交替执行“输出 -> notify -> wait”的对话流程。"""
        # 获取锁
        self.cond.acquire()
        print(self.name + ':来不来打瓦')
        time.sleep(3)
        # 唤醒其他wait状态的线程
        self.cond.notify()
        # 进入wait线程挂起状态,等待notify通知
        self.cond.wait()

        print(self.name + ':王嘉你咋这么坑')
        time.sleep(3)
        self.cond.notify()
        self.cond.wait()

        print(self.name + ':赖皮,对面就是菜狗')
        time.sleep(3)
        self.cond.notify()
        self.cond.wait()

        print(self.name + ':玩这把枪的人简直是赖皮')
        time.sleep(3)
        self.cond.notify()
        # 最后要释放锁
        self.cond.release()


class Wj(threading.Thread):
    """第二位说话者：与 Czj 共用条件变量完成同步。"""
    def __init__(self,cond1,name):
        """初始化具名线程，并保存同一个 Condition 对象。"""
        super().__init__(name = name)
        self.cond = cond1

    def run(self):
        """按照约定顺序回应，并在最后一轮后释放锁。"""
        # 获取锁
        self.cond.acquire()
        print(self.name + ':来')
        time.sleep(3)
        # 唤醒其他wait状态的线程
        self.cond.notify()
        # 进入wait线程挂起状态,等待notify通知
        self.cond.wait()

        print(self.name + ':你看你自己战绩,还好意思说我')
        time.sleep(3)
        self.cond.notify()
        self.cond.wait()

        print(self.name + ':80,这不死？对面好阴啊')
        time.sleep(3)
        self.cond.notify()
        self.cond.wait()

        print(self.name + ':这不是挂？')
        time.sleep(3)
        self.cond.notify()
        # 最后要释放锁
        self.cond.release()


if __name__ == '__main__':
    Czj = Czj(cond,'陈志杰')
    Wj = Wj(cond, '王嘉')
    Czj.start()
    Wj.start()
