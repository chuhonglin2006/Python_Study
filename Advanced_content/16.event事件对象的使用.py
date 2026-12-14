"""
threading.Event 线程事件示例。

Event 是线程间的一次性/可重复开关：
1. wait()：线程阻塞，直到事件被 set；
2. set()：把内部标志设为 True，并唤醒所有等待线程；
3. clear()：把标志重新设为 False，供下一轮等待使用。

主线程先创建 11 个工作线程，等待 5 秒后统一放行，再逐个 join() 等待结束。
"""

import threading
import time

# 创建event对象
# event = threading.Event()


'''
event事件对象的使用
'''


# 1.重置代码中的event对象，使得所有event事件都处于待命状态
# event.clear()
# 2.阻塞线程，等待event指令
# event.wait()
# 3.发送event指令，使得所有设置该event事件的线程执行
# event.set()


class Threading(threading.Thread):
    """工作线程：启动后先报告就绪，再等待共享 Event 发出执行信号。"""
    def __init__(self,event):
        """初始化线程基类并保存主线程共享的 Event 对象。"""
        # 初始化 Thread，同时保存主线程传入的事件对象。
        super().__init__()
        self.event = event


    def run(self):
        """线程入口：wait() 未收到 set 信号前会一直阻塞。"""
        print(f'线程{self.name}已经准备完成')
        # 设置线程等待
        self.event.wait()
        print(f'线程{self.name}开始执行')

if __name__ == '__main__':
    # 创建event对象
    event = threading.Event()
    # 列表推导式来创建线程
    threads = [Threading(event) for _ in range(11)]
    # 调用clear使得所有event事件都处于待命状态
    event.clear()
    # 启动线程
    for thread in threads:
        thread.start()
    time.sleep(5)
    # 发送event指令，使所有设置该event事件的线程执行
    event.set()
    for thread in threads:
        thread.join()
