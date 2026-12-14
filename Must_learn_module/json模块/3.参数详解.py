import json
from datetime import datetime


data = {"name": "张三", "age": 25, "address": {"city": "上海"}}



# 缩进 4 个空格
print(json.dumps(data, indent=4,ensure_ascii=False))


# 保留中文
print(json.dumps(data, ensure_ascii=False))



# 按键排序
datas = {"b": 2, "a": 1, "c": 3}
print(json.dumps(datas, sort_keys=True))



# 自定义分隔符
print(json.dumps(data, separators=('$', '%'),ensure_ascii=False))



# 处理不可序列化对象(当遇到无法序列化的对象时，会调用指定的函数)
data = {
    "name": "张三",
    "birthday": datetime(1998, 5, 20)
}
# 定义处理函数
def serialize(obj):
    if isinstance(obj, datetime):
        return obj.strftime("%Y-%m-%d %H:%M:%S")
    else:
        return None
json_str = json.dumps(data, default=serialize, ensure_ascii=False)
print(json_str)