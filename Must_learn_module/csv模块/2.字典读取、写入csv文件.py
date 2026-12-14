import csv

# 写入csv文件
header = ['name','age']
rows = [
    {'name':'张三','age':18},
    {'name':'李四','age':19},
    {'name':'王五','age':17},
]

with open('text.csv','w',encoding='utf-8') as file:
    # 创建字典写入器
    writer = csv.DictWriter(file,fieldnames=header)

    # 写入表头(在创建字典写入器时已经指定了表头)
    writer.writeheader()

    # 写入行数据
    writer.writerows(rows)



# 读取csv文件
with open('text.csv','r',encoding='utf-8') as f:
    # 创建字典读取器
    reader = csv.DictReader(f)

    # 读取表头
    print(f'表头:{reader.fieldnames}')

    # 读取行
    for row in reader:
        print(f'name:{row['name']}')
        print(f'age:{row['age']}')