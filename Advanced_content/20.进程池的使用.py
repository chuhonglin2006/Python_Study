"""
ProcessPoolExecutor 基础用法。

进程池与线程池的 Future 接口基本一致，但任务运行在独立进程中，适合 CPU
密集型计算。这里用 multiprocessing.cpu_count() 设置工作进程数，并提交三个
模拟耗时任务。

注意：本示例提交任务后没有 result()/map() 或显式 shutdown；要确保全部任务
完成并回收资源，应使用 with 语句或显式 executor.shutdown(wait=True)。
"""

import multiprocessing
from concurrent.futures import ProcessPoolExecutor
import time


'''
其用法与线程池一样，具体可参考     6.线程池的使用
'''



# 创建线程池对象 max_workers指定最大进程程数
# multiprocessing.cpu_count() 可以获得cup核心数
executor = ProcessPoolExecutor(max_workers=multiprocessing.cpu_count())

def use_time(url):
    """在子进程中休眠指定秒数，模拟耗时任务并返回输入值。"""
    time.sleep(url)
    print('任务完成')
    return url

if __name__ == '__main__':
    # submit() 立即返回 Future，三个任务会交给进程池调度。
    executor.submit(use_time,url = 1)
    executor.submit(use_time,url = 2)
    executor.submit(use_time,url = 3)
