import os


# 返回指定目录下所有条目的名称列表,不包含特殊条目'.'和'..'
entries = os.listdir('.')
print(entries)



# os.scandir()也能实现,返回一个迭代器
with os.scandir(path='.') as it:
    for i in it:
        # is_file能判断对象是否为文件
        if i.is_file():
            # .name可以拿到文件名, .stat().st_size能拿到文件大小(字节)
            print(f'文件名:{i.name},大小:{i.stat().st_size}')
        elif i.is_dir():
            print(f'目录:{i.name}')

