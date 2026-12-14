import itertools
import operator


# 生成累积结果序列，默认执行加法操作，也可以指定自定义函数

nums = [1,2,3,4,5]

# 默认：累积和
print(list(itertools.accumulate(nums)))

# 累积乘积
print(list(itertools.accumulate(nums,operator.mul)))

# 累积最大值
print(list(itertools.accumulate(nums,max)))

# 自定义函数(累积差)
print(list(itertools.accumulate(nums,lambda a,b:a - b)))