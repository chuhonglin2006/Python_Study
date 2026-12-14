import string

# 这是 string 模块最常用、最有价值的部分，提供了各种标准字符集的预定义字符串，避免了手动输入和错误。

# 字母相关常量

# 所有小写ASCII字母
print(string.ascii_lowercase)

# 所有大写ASCII字母
print(string.ascii_uppercase)

# 大写+小写
print(string.ascii_letters)


print('-'*50)


# 数子相关常量

# 十进制数字
print(string.digits)

# 十六进制数字
print(string.hexdigits)

# 八进制数字
print(string.octdigits)


print('-'*50)


# 特殊字符常量

# 所有ASCII标点符号
print(string.punctuation)

# 所有空白字符
print(string.whitespace)

# 所有可以打印的ASCII字符
print(string.printable)