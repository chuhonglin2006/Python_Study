import json


# 写入文件时，必须同时设置 ensure_ascii=False 和 encoding="utf-8"，否则中文会乱码：
# 写人文件
data = {
    'name':'小明',
    'age':18,
    'gender':'男'
}

with open('json.txt', 'w',encoding='utf-8') as f:
    json.dump(data,f,ensure_ascii=False)


# 从文件中读取
with open('json.txt', 'r',encoding='utf-8') as f:
    json_ = json.load(f)
print(json_)