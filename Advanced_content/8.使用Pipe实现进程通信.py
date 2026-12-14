"""
使用 multiprocessing.Pipe 在两个进程之间双向或单向发送消息。

Pipe() 默认返回两个 Connection 端点。本示例让 speak 通过 con_1 发送 1 到 9，
hear 通过 con_2 接收，并在读到 9 时退出。

注意：
1. recv() 在无数据时会阻塞，必须确保发送端最终发送数据或关闭连接；
2. 两个进程分别传入不同端点，正好构成一条通信通道；
3. 锁并不是 Pipe 必填项，本例用它演示多个共享操作的协调方式。
"""

from multiprocessing import Process,Pipe,RLock
import time




def speak(msg,con,lock_1):
    """逐项发送数据；send() 会先序列化对象，再写入管道。"""
    for index in msg:
        with lock_1:
            print(f'speak函数发送了:{index}')
            time.sleep(1)
            con.send(index)



def hear(con,lock_2):
    """持续阻塞接收，直到收到约定的结束值 9。"""
    while True:
        with lock_2:
            data = con.recv()
            print(f'hear函数接收到了:{data}')
        if data == 9:
            break



if __name__ == '__main__':
    # Pipe 返回两个端点，一端发送、另一端接收；也支持双向 send/recv。
    con_1, con_2 = Pipe()

    # 把同一把锁传给两端，示意对通信动作的统一协调。
    lock = RLock()


    p1 = Process(target=speak,args=([1,2,3,4,5,6,7,8,9],con_1,lock))
    p2 = Process(target=hear,args=(con_2,lock))

    p1.start()
    p2.start()
