from pathlib import Path

path = Path('E:/py工程文件/学习/必学模块/pathlib模块/3.路径状态检查.py')

# 基本存在检查

# 是否存在
print(path.exists())
# 是否是文件
print(path.is_file())
# 是否是文件
print(path.is_dir())
# 是否是符号连接
print(path.is_symlink())
# 是否是绝对路径
print(path.is_absolute())
