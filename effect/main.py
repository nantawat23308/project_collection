from src.pre_gui import main
from logging_file import ColoredFormatter
import logging
import watlow
import watlow

if __name__ == '__main__':
    main(logging_set='logging.yml')
    tc = watlow.TemperatureController(port='COM7')
    tc.set()
    tc.get()
