import os


# 获取当前工作路径
cwd = os.getcwd()
print(cwd)

# 切换当前工作目录到xxx
os.chdir('E:/py工程文件/学习/Py进阶')
print(os.getcwd())