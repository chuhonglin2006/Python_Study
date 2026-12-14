"""
threading.Semaphore 信号量限流示例。

信号量内部维护一个计数器。acquire() 将计数减一，计数为 0 时线程阻塞；
release() 将计数加一。本文件把初始值设为 3，因此最多同时有 3 个下载线程
运行，模拟“生产者按并发上限创建消费者”的模式。

注意：生产线程在创建 HtmlSpider 前 acquire()，工作线程完成后 release()；
两者必须严格配对，否则并发额度会逐渐耗尽或超过上限。
"""

import threading
import time

'''
控制多线程执行速度
'''

# 模拟网页爬取数据
class HtmlSpider(threading.Thread):
    """模拟下载任务：等待 I/O 完成、报告结果并归还一个并发额度。"""
    def __init__(self,url,num,sems):
        """初始化线程，并保存 URL、任务编号和共享信号量。"""
        # 保存任务编号、URL 和共享信号量，供 run() 使用。
        super().__init__()
        self.url = url
        self.num = num
        self.sem = sems

    def run(self):
        """执行一个模拟 I/O 任务，完成后通过 release() 归还通行证。"""
        # 模拟io操作
        time.sleep(1)
        print(f'任务{self.num}完成!')
        # 释放锁
        self.sem.release()


class UrlProducer(threading.Thread):
    """任务生产者：每获得一个信号量额度就创建一个下载线程。"""
    def __init__(self,sems):
        """初始化线程并保存用于限制并发的信号量。"""
        super().__init__()
        self.sem = sems

    def run(self):
        """循环生成 20 个任务，并通过 acquire() 控制同时运行的消费者数量。"""
        for index in range(1,21):
            # 线程启动前先获取锁
            self.sem.acquire()
            html_thread = HtmlSpider('www.baidu.com',index,self.sem)
            html_thread.start()


if __name__ == '__main__':
    # 创建semaphore实例 value的值是锁的数量
    sem = threading.Semaphore(value=3)
    url_producer = UrlProducer(sem)
    url_producer.start()
