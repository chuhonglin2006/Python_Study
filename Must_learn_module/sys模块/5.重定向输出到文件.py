import sys

# 重定向输出 = 把本来要显示在屏幕上的文字，不显示在屏幕，直接保存到一个文本文件里
# with open('text.txt','w',encoding='utf-8') as file:
#     sys.stdout = file
#     print('print的信息将会被写入文件')
#     sys.stdout.write('标准输出的信息也会写入文件')

# 重定向输入 = 让程序不从键盘读入，而是直接从文件里读数据。
with open('text.txt','r',encoding='utf-8') as file:
    sys.stdin = file
    line = sys.stdin.readline()
    print(f'从文件中读取的数据:{line.strip()}')