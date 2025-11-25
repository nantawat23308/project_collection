import time
import re
import logging
from utility_func import UserDict
from src.instrument.chamber_serial_interface import SrToChamber

log = logging.getLogger(__name__)
QUERY_TEMP_CMD = '? C1\r'
REGEX_TEMP_INT = '.*?(-?\d+).*?'
RAMP_T = "= SP1 {}\r"


def control_chamber_sr(session, target: int, ramp_rate: int) -> bool:
    keys_user = UserDict.keys_user
    target_temp = target
    temperature_target = target
    ramptime = "0 15 0"
    conn = session
    try:
        conn.close()
    except Exception:
        pass
    conn.open()
    log.info('Open Connection')
    log.info('Temperature Target: {}'.format(target))
    log.info('Chamber Ramprate: {}'.format(ramp_rate))
    time.sleep(5)
    # Set Chamber
    # init_chamber(conn, target, ramp_rate)
    int_count = 0
    temp_read = ''
    escapes = ''.join([chr(char) for char in range(1, 32)])
    while True:
        int_count += 1
        if int_count >= 10:
            break
        try:
            time.sleep(5)
            print('Init Chamber')
            temp_read = conn.read_env(QUERY_TEMP_CMD)
            log.debug('Temperature = {}'.format(temp_read))
            print('Temperature = {}'.format(temp_read))
            time.sleep(5)
        except Exception:
            continue
        if temp_read == "''":
            continue
        else:
            break
    temp_temp_read = temp_read
    my_temp_read = re.findall(REGEX_TEMP_INT, temp_temp_read)
    try:
        use_temp_read = int(my_temp_read[0])
    except IndexError:
        try:
            conn.close()
            print("close conn")
        except Exception:
            pass
        conn.open()
        print("open con")
        time.sleep(5)
        print('Init Chamber')
        temp_read = conn.read_env(QUERY_TEMP_CMD)
        print('Temperature = {}'.format(temp_read))
        temp_temp_read = temp_read
        my_temp_read = re.findall(REGEX_TEMP_INT, temp_temp_read)
        use_temp_read = int(my_temp_read[0])
    # if raise index error chamber fail

    log.debug('use temp = {}'.format(use_temp_read))
    log.debug('Target temp = {}'.format(target_temp))
    print('use temp = {}'.format(use_temp_read))
    print('Target temp = {}'.format(target_temp))
    print("<<{}>>".format("-"*50))
    target_temp = int(target_temp)
    if use_temp_read > target_temp:
        temperature = float(use_temp_read) - float(target_temp)
        ramp_rate = float(ramp_rate)
        for ramp_number in range(int(temperature)):
            log.debug('ramp number = {}'.format(ramp_number))
            keys_user['TEMPERATURE_RAMP'] = str(float(use_temp_read) - float(ramp_number + 1))
            log.debug('temp ramp = {}'.format(keys_user['TEMPERATURE_RAMP']))
            print('ramp number = {}'.format(ramp_number))
            print('temp ramp = {}'.format(keys_user['TEMPERATURE_RAMP']))

            conn.write_t_ramp(RAMP_T.format(keys_user['TEMPERATURE_RAMP']))
            wait_time = 60 / ramp_rate
            time.sleep(wait_time)
            conn.read_env(QUERY_TEMP_CMD)
    elif use_temp_read < target_temp:
        temperature = float(target_temp) - float(use_temp_read)
        ramp_rate = float(ramp_rate)
        for ramp_number in range(int(temperature)):
            log.debug('ramp number = {}'.format(ramp_number))
            keys_user['TEMPERATURE_RAMP'] = str(float(use_temp_read) + float(ramp_number + 1))
            log.debug('temp ramp = {}'.format(keys_user['TEMPERATURE_RAMP']))
            print('ramp number = {}'.format(ramp_number))
            print('temp ramp = {}'.format(keys_user['TEMPERATURE_RAMP']))

            conn.write_t_ramp(RAMP_T.format(keys_user['TEMPERATURE_RAMP']))
            wait_time = 60 / ramp_rate
            time.sleep(wait_time)
            conn.read_env(QUERY_TEMP_CMD)
    else:
        temperature = 0
        print('temperature is 0')

    time_second = (float(temperature) / float(ramp_rate)) * 60
    calculated = int(time_second / 30)
    log.debug('Loop ' + str(calculated))
    print('Loop ' + str(calculated))

    for _ in range(calculated + 30):
        a = 0
        b = 0
        result_tem_c = conn.read_env(QUERY_TEMP_CMD)
        time.sleep(5)
        my_temp_read = re.findall(REGEX_TEMP_INT, result_tem_c)
        try:
            a += float(my_temp_read[0])
            b += 1
        except IndexError:
            pass

        result_tem_c = conn.read_env(QUERY_TEMP_CMD)
        time.sleep(5)
        my_temp_read = re.findall(REGEX_TEMP_INT, result_tem_c)
        try:
            a += float(my_temp_read[0])
            b += 1
        except IndexError:
            pass

        result_tem_c = conn.read_env(QUERY_TEMP_CMD)
        time.sleep(5)
        my_temp_read = re.findall(REGEX_TEMP_INT, result_tem_c)
        try:
            a += float(my_temp_read[0])
            b += 1
        except IndexError:
            pass

        temp_read = str(a / b)
        log.debug('Now Temperature = {} and Target Temp = {}'.format(temp_read, temperature_target))
        print('Now Temperature = {} and Target Temp = {}'.format(temp_read, temperature_target))
        temperature_target = int(temperature_target)
        time.sleep(10)
        if (float(temp_read) <= (temperature_target + 1)) and (float(temp_read) >= (temperature_target - 1)):
            break
    else:
        log.debug('Finished Loop but can not ramp')
        print('Finished Loop but can not ramp')
        conn.close()
        return False
    conn.close()
    return True


if __name__ == '__main__':
    conn = SrToChamber(port='COM3', baudrate=9600, timeout=3)
    control_chamber_sr(conn, target=25, ramp_rate=3)
