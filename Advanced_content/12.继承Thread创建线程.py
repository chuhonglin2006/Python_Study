"""
通过继承 threading.Thread 创建线程。

自定义线程类通常重写 run()，把线程要执行的主体封装到对象中。调用 start()
之后由解释器在新线程中执行 run()；不要直接调用 run()，否则任务会在当前线程
同步执行，失去并发效果。

本示例还把 sleep(1) 放在锁内，因此同一时刻只有一个线程能完整执行一轮。
"""

from threading import Thread,RLock
import time


class Speak1Thread(Thread):
    """自定义线程 1：保存文本和锁，并在 run() 中执行循环。"""
    def __init__(self,msg,lock):
        """初始化线程基类，并保存后续 run() 需要的参数。"""
        # 先初始化 Thread 内部状态，才能使用 name、start() 等能力。
        super().__init__()
        self.msg = msg
        self.lock = lock

    def run(self):
        """线程入口：持锁输出一句话并休眠；锁在 with 块结束时释放。"""
        for index in range(1,11):
            with self.lock:
                print(f'我叫{self.msg}')
                time.sleep(1)


class Speak2Thread(Thread):
    """自定义线程 2：沿用相同结构，演示模板的可复用性。"""
    def __init__(self, msg, lock):
        """初始化线程基类，并保存消息和共享锁。"""
        super().__init__()
        self.msg = msg
        self.lock = lock

    def run(self):
        """线程入口：输出第二种文案。"""
        for index in range(1, 11):
            with self.lock:
                print(f'我喜欢{self.msg}')
                time.sleep(1)


if __name__ == '__main__':
    # 两个线程共享同一把锁，所以它们会交替获得执行机会。
    lock = RLock()

    t1 = Speak1Thread('111',lock)
    t2 = Speak2Thread('222',lock)

    t1.start()
    t2.start()
