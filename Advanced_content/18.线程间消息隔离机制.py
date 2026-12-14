"""
threading.local 线程本地存储示例。

普通全局变量由所有线程共享，而 threading.local() 会为每个线程分别维护一份
属性字典。同一个 local_data 变量在主线程、子线程_1 和子线程_2 中读写时互不干扰。

本示例通过启动并 join 一个线程后再启动下一个线程，清楚展示每个线程看到的
初始字典和赋值结果。主线程之前写入的 name 不会被其他线程直接继承。
"""

import threading

'''
使用threading.local来进行线程之间消息隔离，可以使多个线程共用一个变量，但是不相互影响
'''

# 创建threading.local对象
local_data = threading.local()

# 给local_data添加name属性
local_data.name = 'local_data'

class Thread(threading.Thread):
    """演示线程：读取并修改线程本地对象的 name 属性。"""
    def run(self):
        """线程入口：先显示当前线程独立字典，再写入线程名。"""
        print(f'赋值前({self.name}):{local_data.__dict__}')
        # 在子线程中修改local_data的name属性值
        local_data.name = self.name
        print(f'赋值后({self.name}):{local_data.name}')

if __name__ == '__main__':
    # 主线程初始化 local_data；这份值只属于主线程的本地视图。
    print(f'开始前(主线程):{local_data.name}')

    # 依次启动子线程，确保两个线程的输出容易区分。
    t1 = Thread(name='子线程_1')
    t1.start()
    t1.join()

    t2 = Thread(name='子线程_2')
    t2.start()
    t2.join()

    print(f'结束后(主线程):{local_data.name}')
