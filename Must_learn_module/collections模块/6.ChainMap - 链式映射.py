from collections import ChainMap


# 功能：将多个字典或映射组合成一个单一的视图，允许在多个字典中进行查找


dict_1 = {'a':1,'b':2,'c':3}
dict_2 = {'d':4,'e':5,'f':6}
dict_3 = {'g':7,'h':8,'i':9}


# 创建链式映射
cm = ChainMap(dict_1,dict_2,dict_3)
print(cm)

# 查找键
print(cm['a'])
print(cm['e'])
print(cm['i'])

# 获取索引键
print(list(cm.keys()))
# 获取所有值
print(list(cm.values()))


# 获取底层映射列表
print(cm.maps)


# 添加映射到开头
new_dict = {'j':10,'k':11}
cm2 = cm.new_child(new_dict)
print(cm2)