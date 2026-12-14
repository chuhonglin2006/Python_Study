import logging

# 简单的日志记录

'''
DEBUG	10	调试信息，开发阶段用于排查问题
INFO	20	普通信息，记录程序正常运行状态
WARNING	30	警告信息，程序可以继续运行但可能有问题
ERROR	40	错误信息，程序某个功能无法正常运行
CRITICAL	50	严重错误，程序可能无法继续运行

重要规则：只有级别大于等于Logger 设置的级别时，日志消息才会被处理。
'''


# 基本配置 需要在记录日志前调用
# logging.basicConfig(level=logging.DEBUG)

# 记录不同级别的日志
logging.debug('这是调试信息')
logging.info('这是普通信息')
logging.warning('这是警告信息')
logging.error('这是错误信息')
logging.critical('这是严重错误信息')


# 配置日志级别

# 让日志输出info级别以上的日志
# logging.basicConfig(level=logging.INFO)
# logging.debug('这条不会输出')
# logging.info('这条会输出')