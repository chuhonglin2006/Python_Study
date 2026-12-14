import os

# 创建单级目录
os.mkdir('new_file')


# 递归创建多级目录
os.makedirs('new_files/a/b/c',exist_ok=True)


# 删除空目录(只能删除单极目录)
os.rmdir('new_files')


# 递归删除空目录
os.removedirs('new_files/a/b/c')