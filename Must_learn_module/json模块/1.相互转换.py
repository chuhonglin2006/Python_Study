import json


data = {
    'name':'小明',
    'age':18,
    'gender':'男',
}

# 转为json字符串(添加ensure_ascii=False,否则中文等会被转成Unicode编码)
json_str = json.dumps(data,ensure_ascii=False)
print(repr(json_str))


# json转为字典
dic = json.loads(json_str)
print(repr(dic))





