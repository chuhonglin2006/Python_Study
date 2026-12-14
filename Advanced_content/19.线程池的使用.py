"""
ThreadPoolExecutor 的 submit、as_completed、wait 和 map 用法。

本文件创建最大并发数为 3 的线程池，并提交三个模拟耗时任务。当前启用的主线是：
1. submit() 返回 Future，提交动作本身不会阻塞；
2. as_completed() 在任务完成时逐个产出 Future；
3. item.result() 取得返回值；如果任务抛异常，异常会在这里重新抛出。

注释区保留 submit 后逐个 result、cancel、wait 和 map 的对照写法。
"""

from concurrent.futures import ThreadPoolExecutor,as_completed,wait,ALL_COMPLETED
import time

# 创建线程池对象 max_workers指定最大线程数
executor = ThreadPoolExecutor(max_workers=3)


# 定义一个耗时的函数
def use_time(url):
    """把参数当作秒数休眠，模拟 I/O 操作，并返回该参数。"""
    # 耗时操作
    time.sleep(url)
    print('操作完毕')
    return url


# 提交线程(第一个参数传入函数名,若需要参数后面的都是传参,也可以使用关键字传参)
# submit不会阻塞
# task_1 = executor.submit(use_time,url = 2)
# task_2 = executor.submit(use_time,url = 3)
# task_3 = executor.submit(use_time,url = 4)
#
# # 若任务数大于线程数,会等待前面的任务完成后在运行新任务
# task_4 = executor.submit(use_time,url = 1)
# task_5 = executor.submit(use_time,url = 1)
#
#
# # 检查任务是否完成并返回bool值(由于submit方法不会阻塞，一运行就会打印结果)
# print(task_1.done())
#
# # 取消任务执行,前提条件:该任务未放入线程池中,返回一个bool值
# print(task_5.cancel())
#
# # 通过.result方法可以拿到返回的值,是一个阻塞方法(timeout是等待时间，若超出了时间会报错)
# print(task_1.result())
# print(task_2.result())



urls = [1,2,3]

# as_completed方法,根据任务完成快慢返回结果
all_task = [executor.submit(use_time,url) for url in urls]


# wait方法
# 使主线程阻塞，直到指定的条件成立
# wait(all_task,return_when=ALL_COMPLETED)
# print('代码执行完毕')

# 将创建的所有任务放到as_completed中as_completed是一个生成器
# 会拿到结果，在所有任务完成之前是阻塞的
for item in as_completed(all_task):
    # as_completed 给出的是“先完成先产出”的 Future，因此结果顺序可能变化。
    data = item.result()
    print(f'任务结果:{data}')



# map方法
# 会直接获得结果,不会根据任务完成快慢返回结果，根据输入任务顺序返回结果
# for data in executor.map(use_time,urls):
#     print(f'结果:{data}')


