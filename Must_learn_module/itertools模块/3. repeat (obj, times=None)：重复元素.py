import itertools

# 重复生成同一个对象times次，如果不指定times则无限重复\

# 基础用法 重复x次
print(list(itertools.repeat('hello',5)))

# 无限重复截取前x个
print(list(itertools.islice(itertools.repeat('hello'),5)))

