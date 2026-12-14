import sys

# 获取Python版权信息
print(sys.copyright)

# 获取命令行标志
print(sys.flags)

# 获取浮点数信息
print(f"精度: {sys.float_info.dig} 位十进制数")
print(f"最大值: {sys.float_info.max}")
print(f"最小值: {sys.float_info.min}")
print(f"最小精度间隔: {sys.float_info.epsilon}")

# 获取整数信息
print(f"每个数字的位数: {sys.int_info.bits_per_digit}")
print(f"内部表示的大小: {sys.int_info.sizeof_digit} 字节")