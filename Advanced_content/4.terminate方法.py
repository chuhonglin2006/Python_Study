"""
Process.terminate() 与 join() 示例。

本文件演示如何向已启动的子进程 p1 发送终止请求。terminate() 不会等待进程退出，
因此示例紧接着调用 join()，回收已终止的进程资源，避免留下僵尸进程。

注意：terminate() 会立即中断子进程，子进程的 finally 代码、缓存刷新等收尾逻辑
不保证执行。生产环境中应优先使用协作式取消机制。
"""

from multiprocessing import Process
import time


def speak(msg):
    """原本计划循环 30 次，但 p1 很快会被 terminate() 中断。"""
    for index in range(30):
        print(f'我叫{msg}',end='')
        time.sleep(1)

def learn():
    """第二个子进程在 p1 被终止并回收之后才启动。"""
    for index in range(30):
        print(f'我在学习如何打瓦')
        time.sleep(1)


if __name__ == '__main__':

    p1 = Process(target=speak,args=('陈志杰',))
    p2 = Process(target=learn)

    p1.start()


    # terminate() 请求强制结束；join() 等待系统完成清理。
    p1.terminate()
    p1.join()


    p2.start()
