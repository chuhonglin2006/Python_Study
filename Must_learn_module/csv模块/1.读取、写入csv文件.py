import csv


# 写入csv文件

# 要写入的数据
headers = ['name','age','gender']
roes = [
    ['张三','18','男'],
    ['李四','19','男'],
    ['王五','20','女']
]
# 打开文件
with open('text.csv','w',encoding='utf-8') as f:
    # 创建csv写入器
    writer = csv.writer(f)

    # 写入表头
    writer.writerow(headers)

    # 写入表数据
    writer.writerows(roes)


# 读取csv文件

# 打开文件
with open('text.csv','r',encoding='utf-8') as file:
    # 创建csv读取器
    reader = csv.reader(file)

    # 读取表头(第一行)
    header = next(reader)
    print(f'表头:{header}')

    # 遍历剩余行
    for row in reader:
        print(f'行数据:{row}')