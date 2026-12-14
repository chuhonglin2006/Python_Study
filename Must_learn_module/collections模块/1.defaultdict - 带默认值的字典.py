from collections import defaultdict


# 功能：解决普通字典在访问不存在的键时抛出 KeyError 的问题。当访问不存在的键时，defaultdict 会自动创建该键并使用指定的工厂函数生成默认值。


# 使用list作为工厂函数
dd = defaultdict(list)
dd['1'].append(1)
dd['2'].append(2)
dd['3'].append(3)
print(dd)

# 使用int作为工厂函数(默认0)
count = defaultdict(int)
count['1'] = 1
count['2'] = 2
count['3'] = 3
print(count)

# 使用set作为工厂函数
unique = defaultdict(set)
unique['1'].add(1)
unique['1'].add(2)
unique['1'].add(3)
print(unique)

# 其也能通过Key来访问Value 但是key不存在时不会报错
print(unique['1'])
print(unique['2'])