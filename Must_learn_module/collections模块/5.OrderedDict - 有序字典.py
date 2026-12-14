from collections import OrderedDict

# 功能：保留插入顺序的字典子类

# 创建字典

od = OrderedDict()
od['1'] = 1
od['2'] = 2
od['3'] = 3
print(od)


# 移动元素到末尾
od.move_to_end('1')
print(od)

# 移动到开头
od.move_to_end('1',last=False)
print(od)

# 弹出最后一个元素
item = od.popitem()
print(item)
print(od)

# 弹出第一个元素
item = od.popitem(last=False)
print(item)
print(od)