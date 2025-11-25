import serial
import logging
from serial.serialutil import *
log = logging.getLogger(__name__)


class Ser(serial.Serial):
    def write(self, data):
        """Output the given string over the serial port."""
        if not self.sPort:
            raise PortNotOpenError()
        if not isinstance(data, (bytes, bytearray)):
            raise TypeError('expected %s or bytearray, got %s' % (bytes, type(data)))
        self._outstream.write(data)
        return len(data)


class SerialCon(serial.Serial):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.session = None
        self.timeout = 30

    def initial(self, comport=None, baudrate=False, bytesize=8, parity='N', stopbits=1, timeout=30):
        """
            initialize serial connection
        :param comport:n
        :param baudrate:
        :param bytesize:
        :param parity:
        :param stopbits:
        :param timeout:
        :return: sesion
        """
        self.session = serial.Serial(comport, baudrate, bytesize, parity, stopbits, timeout)

