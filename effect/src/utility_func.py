import json
import os
import time
import yaml
import logging
import sys
import coloredlogs


PATH_COMM = ''

LOG = logging.getLogger(__name__)
class UserDict:
    def __init__(self):
        """create dict"""
        pass

    keys_user = {}


def read_json_data(path_file: str) -> dict:
    """
        Load file json
        :param path_file: path file ex. "apollo.script.bu.ex.json:"
        :return data: dict json
    """
    path_file = os.path.join(path_file)
    with open(path_file) as data_file:
        data = json.load(data_file)
    return data


def load_yaml(path: str) -> dict:
    with open(path) as file:
        data = yaml.safe_load(file)
    return data


def get_config(name_key: str) -> None:
    """
    {
    "scpi": {
        "version": {
            "wait_before": 0,
            "send": "*IDN?",
            "receive": "",
            "time_out": 30,
            "expect": ""
            }
        }
    }
    :param name_key for key to call all command from instrument id
    :return: None
    """
    key_dict = UserDict.keys_user
    cm = read_json_data(PATH_COMM)
    try:
        cm = cm[name_key]
    except KeyError:
        print("NO key in command file")

    for key, val in cm.items():
        key_dict[key] = val
        for key2, val2, in val.items():
            key_dict[key][val] = val2


