import os

# os.path.expanduser(path): 将 ~ 或 ~user 替换为对应用户的主目录。
# os.path.expandvars(path): 展开环境变量，%USERPROFILE% 用户主文件夹,%TEMP% 临时文件夹,%APPDATA% 应用配置目录


home = os.path.expanduser('~')
print(home)


path_with_var = os.path.expandvars('%USERPROFILE%')
print(path_with_var)