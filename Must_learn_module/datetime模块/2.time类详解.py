import datetime

# time类表示一天中的时分秒,不包含日期信息

# 获取时间
# 创建time对象
t1 = datetime.time(10,10,10,100000)
print(t1)

# 从字符串创建
t2 = datetime.time.fromisoformat('10:10:10.10000')
print(t2)



print('---------------')



# time属性和方法
t = datetime.time(10,10,10,100000)

# 获取时分秒
print(f'时:{t.hour},分:{t.minute},秒:{t.second},微秒:{t.microsecond}')

# 获取字符串格式时间
print(t.isoformat())

# 替换时间
t_new = t.replace(hour=1,minute=1,second=1,microsecond=1)
print(t_new)