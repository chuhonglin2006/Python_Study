import os


# 获取文件或目录的详细信息，返回一个 os.stat_result 对象。
# st_mode: 文件类型和权限（可用 stat 模块解析）
# st_size: 文件大小（字节）
# st_atime: 最后访问时间（浮点数）
# st_mtime: 最后修改时间
# st_ctime: 创建时间（Unix）或元数据修改时间（Windows）
info = os.stat('text.txt')
print(f'大小:{info.st_size}字节')
print(f'修改时间:{info.st_mtime}')



#os.lstat()与 stat类似,但如果是符号链接,则返回链接本身的信息,而不是目标文件。

# 文件大小
size = os.path.getsize("text.txt")
print(f'大小:{size}字节')
# 最后修改时间
mtime = os.path.getmtime("text.txt")
print(f'修改时间:{mtime}')
# 最后访问时间
atime = os.path.getatime("text.txt")
print(f'最后访问时间:{atime}')
# 创建时间（Windows下是创建时间，Unix下是 st_ctime）
ctime = os.path.getctime("text.txt")
print(f'创建时间:{ctime}')