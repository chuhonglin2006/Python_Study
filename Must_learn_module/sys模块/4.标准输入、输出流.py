import sys

# 标准输出
sys.stdout.write('Hello World')

# 刷新缓冲区
sys.stdout.flush()

# 标准错误
sys.stderr.write('错误!')

print('')

# 标准输入
print('请输入文字:')
line = sys.stdin.readline()
print(f'你输入了:{line.strip()}')