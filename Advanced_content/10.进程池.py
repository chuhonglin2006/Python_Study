"""
concurrent.futures.ProcessPoolExecutor 进程池示例。

进程池复用固定数量的工作进程，适合 CPU 密集型任务。文件包含三种常见用法：
1. submit() + Future.result()：提交多个任务后分别取结果；
2. as_completed()：按任务完成先后处理 Future；
3. map()：按输入顺序一次性取得全部结果。

文件末尾启用的是上下文管理器和 map() 写法，前两种写法保留为注释供对照学习。
"""

from concurrent.futures import ProcessPoolExecutor,as_completed




def sun(list_1):
    """对一组整数求和，模拟可以由工作进程独立完成的 CPU 任务。"""
    result = 0
    for nums in list_1:
        result += nums
    return result




if __name__ == '__main__':
    # 下面三份相同的数据用于演示把三个独立任务分给进程池。
    # executor = ProcessPoolExecutor(3)
    data_list_1 = [1,2,3,4,5,6,7,8,9]
    data_list_2 = [1,2,3,4,5,6,7,8,9]
    data_list_3 = [1,2,3,4,5,6,7,8,9]
    # result_1 = executor.submit(sun,data_list_1)
    # result_2 = executor.submit(sun,data_list_2)
    # result_3 = executor.submit(sun,data_list_3)
    # executor.shutdown(wait=True)
    # print(result_1.result())
    # print(result_2.result())
    # print(result_3.result())





    # futures = [executor.submit(sun, data_list_1) for index in range(1, 8)]
    # result_list = []
    # for f in as_completed(futures):
    #     result_list.append(f.result())
    # executor.shutdown(wait=True)
    # print(result_list)


    # with 块结束时自动调用 shutdown(wait=True)，等待任务并释放进程资源。
    with ProcessPoolExecutor(3) as executor:
        # map 会按输入列表的原始顺序返回结果，而不是按任务完成顺序。
        results = executor.map(sun,[data_list_1,data_list_2,data_list_3])
        print(list(results))


