import datetime

# 将日期转换为时间字符串
dt = datetime.datetime.now()

'''
%Y 年
%m 月
%d 日
%H 时
%M 分
%S 秒
'''

# 将日期转为字符串
print(repr(dt.strftime('%Y-%m-%d %H:%M:%S')))

# 将字符串转为日期
print(repr(datetime.datetime.strptime('1970-01-01 0:0:0','%Y-%m-%d %H:%M:%S')))