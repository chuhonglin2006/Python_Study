from collections import Counter

# 功能：专门用于计数的字典子类，可以方便地统计可迭代对象中元素的出现次数。

# 统计列表元素
nums = [1,2,3,4,5,5]
count = Counter(nums)
print(count)

# 统计字符串中字符
strs = 'asoajsiahduioqhbfkdc'
count_2 = Counter(strs)
print(count_2)

# 统计单词
words = 'the quick brown fox jumps over the lazy dog'
count_3 = Counter(words.split())
print(count_3)