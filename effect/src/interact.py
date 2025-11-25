# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import json
from src.instrument.visa_con_interface import VisaConn
from utility_func import read_json_data


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    rm = VisaConn()
    rm.initialize(resource='USB0::0x0957::0x0618::TW48100197::INSTR', id_query=True)
    rm.clear_status()
    cm = read_json_data("C:\\Users\\cppadmin\\Desktop\\Project\\manuel_command_eq.json")
    cm = cm[rm.model]
    # print(rm.query('UNIT:ENV?'))
    print(rm.query(cm["current_measure_ac"]))
    print(rm.query(cm['version']))
    # print(line)

