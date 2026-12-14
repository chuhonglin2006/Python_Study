import datetime

# datetime是date和time的组合

# 获取时间信息
# 创建datetime对象
dt1 = datetime.datetime(2026,5,12,10,10,10,100000)
print(dt1)

# 获取当前时间信息
dt2 = datetime.datetime.now()
print(dt2)

# 获取当前UTC时间
dt3 = datetime.datetime.now(datetime.UTC)
print(dt3)

# 从时间戳创建
import time
timestamp = time.time()
# 本地时间
dt4 = datetime.datetime.fromtimestamp(timestamp)
print(dt4)
# UTC时间
dt5 = datetime.datetime.fromtimestamp(timestamp,datetime.UTC)
print(dt5)

# 从字符串格式创建
dt6 = datetime.datetime.fromisoformat('1970-01-01T00:00:00.000000')
print(dt6)

# 从date和time组合创建
d = datetime.date(1970,1,1)
t = datetime.time(0,0,0)
dt7 = datetime.datetime.combine(d,t)
print(dt7)



print('---------------')



# datetime对象属性和方法

dt = datetime.datetime.now()
# 获取年月日时分秒
print(f'年:{dt.year},月:{dt.month},日:{dt.day},时:{dt.hour},分:{dt.month},秒:{dt.second}')

# 获取date和time部分
print(f'date部分:{dt.date()},time部分:{dt.time()}')

# 获取星期
print(dt.isoweekday())

# 获取字符串格式
print(dt.isoformat())

# 替换
dt_new = dt.replace(year=1970,month=1,day=1,hour=0,minute=0,second=0)
print(dt_new)

# 转为时间戳
timestamp = dt.timestamp()
print(timestamp)

# 转换为元组
timetuple = dt.timetuple()
print(timetuple)