import os

# 重命名
os.rename('text.txt','a.txt')


# 移动文件
os.rename('a.txt', 'E:/py工程文件/学习/必学模块/a.txt')


# os.replace()与os.rename()类似,但如果 dst 已存在,会原子性地替换它
os.replace('a.txt', '/必学模块/os模块/a.txt')