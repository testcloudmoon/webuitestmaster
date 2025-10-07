# -*- coding:utf-8 -*-
import logging
from logging.handlers import RotatingFileHandler
import time
import colorlog
from config import setting
import os

log_path = setting.FILE_PATH['log']
if not os.path.exists(log_path):
    os.mkdir(log_path)

logfile_name = log_path + r"\test.{}.log".format(time.strftime('%Y%m%d'))


class RecordLog:
    def __init__(self):
        pass

    @classmethod
    def log_color(cls):
        log_color_config = {
            'DEBUG': 'cyan',
            'INFO': 'green',
            'WARNING': 'yellow',
            'ERROR': 'red',
            'CRITICAL': 'red'
        }
        formatter = colorlog.ColoredFormatter(
            '%(log_color)s %(levelname)s - %(asctime)s - %(filename)s:%(lineno)d -[%(module)s:%(funcName)s] - %(message)s',
            log_colors=log_color_config)
        return formatter

    def output_logging(self):
        logger = logging.getLogger(__name__)
        stream_format = self.log_color()
        if not logger.handlers:
            logger.setLevel(logging.DEBUG)
            log_format = logging.Formatter(
                '%(levelname)s - %(asctime)s - %(filename)s:%(lineno)d -[%(module)s:%(funcName)s] - %(message)s'
            )
            sh = logging.StreamHandler()
            sh.setLevel(logging.DEBUG)
            sh.setFormatter(stream_format)
            logger.addHandler(sh)
            fh = RotatingFileHandler(filename=logfile_name, mode='a', maxBytes=5242880, backupCount=7, encoding='utf-8')
            fh.setLevel(logging.DEBUG)
            fh.setFormatter(log_format)
            logger.addHandler(fh)
        return logger


# 调试一下能不能打印成功
rec = RecordLog()
logs = rec.output_logging()
# logs.info('这是info日志信息')
# logs.error('这是error日志信息')
# logs.debug('这是debug日志信息')
# logs.warning('这是warning日志信息')
# logs.critical('这是critical日志信息')