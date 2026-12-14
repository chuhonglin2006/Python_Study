import os

# os.path.exists(path): 是否存在
# os.path.isfile(path): 是否为普通文件
# os.path.isdir(path): 是否为目录
# os.path.islink(path): 是否为符号链接
# os.path.ismount(path): 是否为挂载点



if os.path.exists('text.txt'):
    if os.path.isfile('text.txt'):
        print('一个文件')
    elif os.path.isdir('text.txt'):
        print('一个目录')