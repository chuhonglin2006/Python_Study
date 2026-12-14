"""
multiprocessing.Process.join() 示例。

join() 会阻塞当前进程，直到指定的子进程结束。本文件先启动 p1 并等待它完成，
然后才启动 p2，因此两个任务呈现严格的先后顺序。

对比：如果先启动两个进程再分别 join，它们会先并发执行，主进程只是等待二者结束。
"""

from multiprocessing import Process
import time



def speak_1(msg):
    """每隔 0.5 秒输出一次指定文本，共输出 20 次。"""
    for index in range(20):
        print(msg)
        time.sleep(0.5)


def speak_2(msg):
    """第二个可独立执行的任务，结构与 speak_1 相同。"""
    for index in range(20):
        print(msg)
        time.sleep(0.5)



if __name__ == '__main__':
    p1 = Process(target=speak_1,args=('111',))
    p2 = Process(target=speak_2,args=('222',))

    p1.start()
    # 这里等待 p1 结束后才继续，所以 p2 的启动会被推迟约 10 秒。
    p1.join()
    p2.start()
