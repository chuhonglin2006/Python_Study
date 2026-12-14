"""
守护进程（daemon process）示例。

守护进程会随主进程退出而自动结束，适合运行非关键的监控或后台轮询任务。
本文件让子进程持续读取 log.txt 的行数，同时主进程每秒追加一行。

关键点：
1. daemon=True 必须在 start() 之前设置；
2. 守护进程不能可靠地启动自己的子进程；
3. 本示例中主进程写完 10 行后退出，读取进程也会随之结束。
"""

from multiprocessing import Process
import time



def read():
    """循环读取日志文件并输出当前行数；文件尚不存在时输出 0。"""
    while True:
        try:
            with open(file='log.txt', mode='r', encoding='utf-8') as file:
                print(len(file.readlines()))
                time.sleep(1)
        # 教程为了突出“文件可能不存在”的兜底行为，这里使用了宽泛捕获。
        except:
            print(0)





if __name__ == '__main__':
    # daemon=True 表示主进程结束时由解释器终止该后台进程。
    p1 = Process(target=read,daemon=True)
    p1.start()

    # 追加模式不会覆盖已有内容；flush() 让读取进程尽快看到最新数据。
    with open(file='log.txt',mode='a',encoding='utf-8') as f:
        for index in range(1,11):
            f.write(f'{index}\n')
            f.flush()
            time.sleep(1)

