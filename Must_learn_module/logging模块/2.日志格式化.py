import logging


'''
使用format参数自定义日志格式，常用字段：

%(asctime)s	日志记录时间，默认格式YYYY-MM-DD HH:MM:SS,sss
%(name)s	Logger 的名称
%(levelname)s	日志级别名称
%(levelno)s	日志级别数值
%(message)s	日志消息内容
%(module)s	模块名（不带.py 后缀）
%(filename)s	文件名（带.py 后缀）
%(funcName)s	函数名
%(lineno)d	日志记录所在行号
%(process)d	进程 ID
%(thread)d	线程 ID
%(threadName)s	线程名
'''


# 自定义日志格式
logging.basicConfig(level=logging.DEBUG,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s',
                    # 自定义时间格式
                    datefmt='%Y-%m-%d %H:%M:%S'
                    )

logging.debug('调试信息')