import logging
import json
from msilib.schema import Error

log = logging.getLogger(__name__)

def area_check(current_area, area_check):
    log.info("##########################Area check########################")
    log.info("Current area: %s" % current_area)
    log.info("Area check: %s" % area_check)
    test_stations = {"station":{
        "Bosshogg LC": {
            "pid": "NCS1K4-1.2T-K9="},
        "Flash":{
            "pid": "NCS1K4-1.2TL-K9="},
        }}
    test_stations = json.dumps(test_stations)

    current_area = test_stations["station"]
    area_check = test_stations["station"]
    gui_type = "engineering"
    #test_stations = station.get("test_stations", [station])
    if current_area == "Bosshogg LC" or area_check == "Bosshogg LC":
        print("hello world")
        print(gui_type)
    else: 
        print()
        
area_check("Bosshogg LC","Bosshogg LC")