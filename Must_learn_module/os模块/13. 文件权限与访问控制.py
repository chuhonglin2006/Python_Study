import os


# 检测读写权限
a = os.access('text.txt',os.R_OK and os.W_OK)
print(a)
