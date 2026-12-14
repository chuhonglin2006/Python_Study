import os


# 获取环境变量
print(os.getenv('path',default=None)) # 不存在返回default的值
print(os.environ['path'])  # 不存在抛出异常
print(os.environ.get('path',default=None)) # 不存在返回default的值


# 添加环境变量
# 只在当前这一个 Python 进程里生效不会写到系统、不会写到终端、不会永久保存，关掉程序就没了，别的程序也看不到
os.environ['a'] = 'hello'
print(os.getenv('a'))

# 删除环境变量
del os.environ['a'] # 不存在抛出异常
print(os.getenv('a'))