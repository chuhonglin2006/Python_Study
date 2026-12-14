"""
本文件演示如何使用 multiprocessing.Process 创建两个独立的 Python 进程。

核心知识点：
1. target 接收子进程启动后要执行的函数，args 用于按位置传参；
2. 两个 start() 调用会先后启动进程，但它们的打印顺序取决于操作系统调度；
3. Windows 使用“spawn”方式创建进程，因此启动代码必须放在
   if __name__ == '__main__': 保护块内，避免模块被重新导入时再次创建进程。

运行效果：两个进程各自循环 10 次并休眠，主进程不会等待它们结束。
"""

from multiprocessing import Process
import time


def speak(msg):
    """在子进程中循环输出名字；循环变量在这里仅用于控制执行次数。"""
    for index in range(10):
        print(f'我叫{msg}',end='')
        time.sleep(1)

def learn():
    """在另一个子进程中模拟学习任务，每次输出后休眠 1 秒。"""
    for index in range(10):
        print(f'我在学习如何打瓦')
        time.sleep(1)


if __name__ == '__main__':

    # 使用函数名而不是函数调用结果作为 target；args 必须是元组，单参数末尾要保留逗号。
    p1 = Process(target=speak,args=('陈志杰',))
    p2 = Process(target=learn)

    # start() 只负责启动子进程，不会像 join() 那样阻塞主进程。
    p1.start()
    p2.start()
