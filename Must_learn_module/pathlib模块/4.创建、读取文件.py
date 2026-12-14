from pathlib import Path



# 创建文件
Path('test.txt').touch()

# 创建并写入内容
Path('test.txt').write_text('Hello World',encoding='utf-8')

# 创建并写入二进制数据
Path('test.txt').write_bytes(b'0100100001100101011011000110110001101111001000000101011101101111011100100110110001100100')


print('-'*50)


# 读取文件

# 读取文本文件
content = Path('test.txt').read_text(encoding='utf-8')
print(content)

# 读取二进制文件
data = Path('test.txt').read_bytes()
print(data)

# open方式
with Path('test.txt').open('r',encoding='utf-8') as file:
    line = file.readline()
    print(line)