from pathlib import Path

path = Path('E:/py工程文件/学习/必学模块/pathlib模块/2.获取路径组成.py')

# 获取文件名
print(path.name)

# 获取文件后缀
print(path.suffix)

# 获取父级目录列表
print(path.parent)

# 获取路径根目录
print(path.root)

# 获取路径根目录+驱动器
print(path.anchor)

# 路径分解为元组
print(path.parts)