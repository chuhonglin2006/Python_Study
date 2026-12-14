"""
ThreadPoolExecutor 线程池的 map() 用法。

线程池会复用固定数量的工作线程，适合大量 I/O 等待任务。这里最多同时运行
3 个任务；function() 持锁完成一次输出后返回参数，map() 最终按输入顺序收集
返回值。
"""

from concurrent.futures import ThreadPoolExecutor
from threading import RLock
import time


def function(msg,lock):
    """线程池任务：短暂持锁并返回原参数，便于观察 map 的结果顺序。"""
    for index in range(1):
        with lock:
            print(msg)
            time.sleep(1)
    return msg



if __name__ == '__main__':
    # 离开 with 块会自动关闭线程池并等待已提交任务完成。
    with ThreadPoolExecutor(3) as threadPool:
        lock = RLock()
        # 两个可迭代对象按位置配对：三个 msg 分别和三个相同的 lock 组合。
        results = threadPool.map(function,[1,2,3],[lock]*3)
        print(list(results))
