import os


# os.getpid(): 返回当前进程 ID。
# os.getppid(): 返回父进程的 ID。

print(f"当前进程PID: {os.getpid()}")
print(f"父进程PID: {os.getppid()}")


# os.cpu_count(): 返回 CPU 数量（逻辑核心）。

print("CPU 数量:", os.cpu_count())