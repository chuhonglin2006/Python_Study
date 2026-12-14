import sys,time


'''
需要在控制台中运行才有效果
'''


# 不刷新缓冲区 2秒后才会打印
print('正在处理...',end='')
time.sleep(2)
print('完成')

print('---------------------------')

# 手动刷新缓冲区 立刻显示
print('正在处理...',end='',flush=True)
time.sleep(2)
print('完成')

print('---------------------------')

# 使用sys的刷新
sys.stdout.write('正在处理...')
sys.stdout.flush()
time.sleep(2)
sys.stdout.write('完成')