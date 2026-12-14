import string


# 单词首字母大写
# 功能：将字符串中每个单词的首字母大写，其余字母小写

str_1 = 'hello python'
print(string.capwords(str_1))


# 创建字符转换表
# 功能：创建字符转换表，供 str.translate() 方法使用

# 1.字典映射
trans_1 = str.maketrans({'a':'1','b':'2','c':'3'})
print('abcabc'.translate(trans_1))

# 2.字符串映射
trans_2 = str.maketrans('abc','123')
print('abcabc'.translate(trans_2))

# 3.删除包含字符
trans_3 = str.maketrans('abc','123','d')
print('abcdabcd'.translate(trans_3))

# 4.替换指定字符(将所有a换成b)
trans_4 = str.maketrans('a','b')
print('abcdabcd'.translate(trans_4))

# 5.删除指定字符
trans_5 = str.maketrans('','','c')
print('ccccca'.translate(trans_5))