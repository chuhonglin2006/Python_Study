import os

path = 'E:/py工程文件/学习/必学模块/os模块/text.txt'


# os.path.split(path): 返回 (head, tail) 元组，其中 tail 是路径的最后一部分。
head,tail = os.path.split(path)
print(head)
print(tail)


# os.path.dirname(path): 等价于 split(path)[0]
# os.path.basename(path): 等价于 split(path)[1]
tail_2 = os.path.basename(path)
head_2 = os.path.dirname(path)
print(head_2)
print(tail_2)


# os.path.join(path1, path2, ...): 智能拼接路径，自动使用正确的路径分隔符。
full = os.path.join('py工程文件','学习','必学模块','os模块','text.txt')
print(full)


# os.path.abspath(path): 返回绝对路径。
# os.path.realpath(path): 返回真实路径，消除符号链接和 .. 等。
abs_path = os.path.abspath('text.txt')
real_path = os.path.realpath('text.txt')
print(abs_path)
print(real_path)

