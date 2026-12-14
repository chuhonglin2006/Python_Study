"""
通过继承 multiprocessing.Process 自定义进程类。

另一种创建进程的方式是重写 run()。调用 start() 后，操作系统会在新进程中自动
执行 run()，而不是直接调用 run()。

与函数式 Process(target=...) 相比，继承方式适合把状态和行为封装到进程对象中；
若只是执行一个简单函数，通常优先使用 target 写法。
"""

from multiprocessing import Process
import time

class Speak1Process(Process):
    """自定义第一个子进程，保存消息并通过 run() 定义进程主体。"""
    def __init__(self, msg):
        """初始化 Process 基类并保存子进程要输出的消息。"""
        # 必须初始化父类 Process，否则 start() 所需的内部状态不存在。
        super().__init__()
        self.msg = msg

    def run(self):
        """进程入口：在新进程中循环输出消息。"""
        for index in range(10):
            print(f'我叫{self.msg}',end='')
            time.sleep(1)






class Speak2Process(Process):
    """自定义第二个子进程，演示同一套继承模板。"""
    def __init__(self, msg,):
        """初始化 Process 基类并保存进程参数。"""
        super().__init__()
        self.msg = msg


    def run(self):
        """进程入口：输出第二种文案。"""
        for index in range(10):
            print(f'我喜欢说:{self.msg}')
            time.sleep(1)




if __name__ == '__main__':
    # 实例化时只保存参数；真正的进程任务要等 start() 调用后执行。
    p1 = Speak1Process('陈志杰')
    p2 = Speak2Process('赖皮')
    p1.start()
    p2.start()
