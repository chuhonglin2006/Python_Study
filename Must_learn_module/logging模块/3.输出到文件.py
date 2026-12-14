import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='log.log', # 日志文件名
    filemode='a', # 写入模式
    encoding='utf-8' # 写入编码
)

logging.debug('这条信息将会写入文件')