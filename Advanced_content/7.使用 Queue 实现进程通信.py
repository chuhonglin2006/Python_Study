"""
使用 multiprocessing.Queue 在两个进程之间传递数据。

生产者 speak 每隔 1 秒放入一个整数，消费者 hear 持续检查并取出队列内容。
Queue 内部处理了跨进程加锁和序列化，因此是简单的单向进程通信方式。

示例中的消费者使用 while True 持续运行，主进程没有 join()，程序如何结束取决于
终端/运行方式。实际项目应增加结束标记（如 None），让消费者能够正常退出。
"""

from multiprocessing import Process,Queue
import time



def speak(q_1):
    """生产者：按 0 到 9 的顺序向共享队列写入整数。"""
    for index in range(10):
        print(f'放入了:{index}')
        q_1.put(index)
        time.sleep(1)

def hear(q_1):
    """消费者：队列非空时取出一条数据；空队列时快速轮询。"""
    while True:
        if not q_1.empty():
            print(f'取出了:{q_1.get()}')



if __name__ == '__main__':
    # 该队列对象会被两个子进程共同引用，是通信所依赖的跨进程容器。
    q_1 = Queue()
    p1 = Process(target=speak,args=(q_1,))
    p2 = Process(target=hear,args=(q_1,))


    p1.start()
    p2.start()
