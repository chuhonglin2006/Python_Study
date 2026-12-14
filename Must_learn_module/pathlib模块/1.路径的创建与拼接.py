from pathlib import Path

# 1.创建路径对象

# 创建当前工作目录
current_dir = Path('.')
print(current_dir)

# 创建绝对路径
abs_path = Path('E:/py工程文件/学习/必学模块/pathlib模块')
print(abs_path)

# 创建相对路径
rel_path = Path('data/file.txt')
print(rel_path)

# 特殊路径
home_dir = Path.home()
print(f'用户主目录:{home_dir}')
cwd = Path.cwd()
print(f'当前工作目录:{cwd}')


print('-'*50)


# 路径拼接

# 基础拼接
data_dir = Path('pathlib模块')
config_file = data_dir / '1.路径的创建与拼接.py'
print(config_file)

# 混合字符串和Path拼接
lig_file = Path.home() / '1.路径的创建与拼接.py'
print(lig_file)

# 多个路径拼接
parts = ['A','a','main.py']
main_file = Path(*parts)
print(main_file)