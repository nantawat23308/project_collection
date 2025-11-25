from ssl import cert_time_to_seconds
import pandas as pd
import logging
import json
log = logging.getLogger(__name__)


test_stations = {"station":{
    "Bosshogg LC": {
        "pid": "NCS1K4-1.2T-K9="},
    "Flash":{
        "pid": "NCS1K4-1.2TL-K9="}
    }}

import os
current_path = os.path.dirname(os.path.abspath(__file__))
print('This Path:', current_path)
scripts_path = current_path[:current_path.index('30')]