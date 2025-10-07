# 导包
import pymysql
from util_tools.handle_data.configParse import ConfigParse
from util_tools.logs_util.recordlog import logs

conf = ConfigParse()

class ConnectMysql:

    def __init__(self):
        self.conf = {
            'host': conf.get_section_mysql('host'),
            'port': int(conf.get_section_mysql('port')),
            'user': conf.get_section_mysql('username'),
            'password': conf.get_section_mysql('password'),
            'database': conf.get_section_mysql('database')
        }
        try:
            self.conn = pymysql.connect(**self.conf)
            self.cursor = self.conn.cursor(cursor=pymysql.cursors.DictCursor)
            logs.info(f'成功连接到数据库，数据库ip为：{self.conf.get("host")}')
        except Exception as e:
            logs.error(f'连接数据库失败，原因为：{e}')

    def close(self):
        if self.conn and self.cursor:
            self.conn.close()
            self.cursor.close()
        return True

    def query(self, sql, fetchall=False):
        try:
            self.cursor.execute(sql)
            self.conn.commit()
            if fetchall:
                res = self.cursor.fetchall()
            else:
                res = self.cursor.fetchone()
            return res
        except Exception as e:
            logs.error(f'查询数据库内容出现异常，原因为：{e}')
        finally:
            self.close()

    def delete(self, sql):
        try:
            self.cursor.execute(sql)
            self.conn.commit()
            logs.info('数据库数据删除成功！')
        except Exception as e:
            logs.error(f'查询数据库内容出现异常，原因为：{e}')
        finally:
            self.close()