import json
from util_tools.logs_util.recordlog import logs

def read_json(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            data_list_tuple = [tuple(data_dict.values()) for data_dict in data]
        return data_list_tuple
    except Exception as e:
        logs.error(f'读取Json文件异常，异常原因为：{e}')