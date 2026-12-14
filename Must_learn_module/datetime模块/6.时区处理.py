import datetime


'''
基本时区概念:
naive 对象：不包含时区信息的datetime对象，无法确定具体的时间点
aware 对象：包含时区信息的datetime对象，可以确定具体的时间点
'''


# 创建UTC时区  给时间打上时区标签，解决不同地区时间错乱、时间换算、接口统一 UTC 时间问题
utc_tz = datetime.timezone.utc
print(utc_tz)

# 创建东八时区(北京时间)
beijing_tz = datetime.timezone(datetime.timedelta(hours=8),name='Asia/BeiJing')
print(beijing_tz)

# 创建带时区的datetime对象
dt_utc = datetime.datetime.now(tz=utc_tz)
print(dt_utc)

# 时区转换
dt_beijing = dt_utc.astimezone(beijing_tz)
print(dt_beijing)



print('---------------')



# 为naive对象添加时区信息
# 创建一个naive对象
dt_naive = datetime.datetime.now()
print(dt_naive.tzinfo)

# 为naive对象添加时区信息
dt_aware = dt_naive.replace(tzinfo=beijing_tz)
print(dt_aware)
