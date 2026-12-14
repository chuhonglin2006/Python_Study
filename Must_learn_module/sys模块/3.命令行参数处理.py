import sys


print(f'脚本名称:{sys.argv[0]}')
print(f'参数个数:{len(sys.argv) - 1}')
print(f'所有参数:{sys.argv}')

# 获取并显示运行 Python 脚本时，用户输入的所有命令行参数。
for i, arg in enumerate(sys.argv[1:], 1):
    print(f"参数 {i}: {arg}")