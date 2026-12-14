import datetime

# timedelta类用来计算两个日期或时间的差值


# 创建timedelta对象(里面可以传递具体时间参数)
td1 = datetime.timedelta()
print(td1)



print('---------------')



# timedelta属性和方法
td = datetime.timedelta(days=1,hours=0,minutes=0,seconds=0)

# 获取总秒数
print(td.total_seconds())

# 获取天秒(没有时,分)
print(f'天:{td.days},秒:{td.seconds}')



print('---------------')



# 时间加减法运算

now = datetime.datetime.now()
print(f'当前时间:{now}')

# 加天数
new_dt_1 = now + datetime.timedelta(days=7)
print(f'更新后时间:{new_dt_1}')

# 减天数
new_dt_2 = now - datetime.timedelta(days=7)
print(f'更新后时间:{new_dt_2}')

# 加时分秒(减同理)
new_dt_3 = now + datetime.timedelta(hours=1,minutes=1,seconds=1)
print(new_dt_3)

# 计算两个时间差
d1 = datetime.datetime(1970,1,1,0,0,0)
d2 = datetime.datetime.now()
delta = d2 -  d1
print(f'时间差;{delta}')