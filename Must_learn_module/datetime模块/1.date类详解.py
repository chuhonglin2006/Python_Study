import datetime

# date类表示一个日期,不包含时间信息

# 获取日期
# 创建date对象
d1 = datetime.date(2026,5,12)
print(d1)

# 获取当前日期
d2 = datetime.date.today()
print(d2)

# 从时间戳创建
import time
# 获取时间戳
timestamp = time.time()
d3 = datetime.date.fromtimestamp(timestamp)
print(d3)

# 从字符串获取
d4 = datetime.date.fromisoformat('2026-05-12')
print(d4)

# 从公公历序数创建(1年1月1日为1)
d5 = datetime.date.fromordinal(739750)
print(d5)



print('--------------------')



# date对象属性和方法
# 获取年,月,日
d = datetime.date(2026,5,12)
print(f'年:{d.year},月:{d.month},日:{d.day}')

# 获取星期
print(d.isoweekday())

# 获取字符串格式日期
print(d.isoformat())

# 获取公历序数
print(d.toordinal())

# 替换日期
d_new = d.replace(year=1970,month=1,day=1)
print(d_new)

# 转换时间为元组
timetuple = d.timetuple()
print(timetuple)

