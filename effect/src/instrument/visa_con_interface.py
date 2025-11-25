"""
lib handler VISA using pyvisa in python3
self connection on code and initial NI resource name
optional assign command file to init by model name in manuel_command_eq.json

autor: nsrisu
vers: 1
"""

import pyvisa
from pyvisa import errors
import logging
import json
log = logging.getLogger(__name__)


class VisaConn(object):
    def __init__(self, resource=None, id_query: bool = False, reset: bool = False):
        self.visa_rm = None
        self.session = None
        self.id = ''

        # equipment id
        self.Manufacturer = ''
        self.model = ''
        self.serial_number = ''
        self.extr = ''

        self.resource = resource
        self.reset = reset
        self.model_query = ''
        if resource is not None:
            self.initialize(resource, id_query, reset)
        else:
            log.error("Need Provide Resource Name")
            raise errors.InvalidSession

    def initialize(self, resource=None, id_query: bool = False, reset: bool = False) -> None:
        """
            initialize visa connection
        :param resource: VISA resource name (e.g. "GPIB0::4::INSTR")
        :param id_query:
        :param reset:
        :return: sesion
        """
        self.visa_rm = pyvisa.ResourceManager()
        self.open_resource(resource)
        if id_query:
            self.id = self.get_id()
            self.Manufacturer, self.model, self.serial_number, self.extr = self.id.split(",")
            log.info("Initial Intrument : %s" % self.id)
            log.info("Manufacturer: %s" % self.Manufacturer)
            log.info("model: %s" % self.model)
            log.info("serial_number: %s" % self.serial_number)
            log.info("extr: %s" % self.extr)
            print(self.id)

        if reset:
            self.reset_instr()

        log.info("DRIVER_VISAIO: session %s" % self.session)
        self.session.clear()

    def list_resource(self):
        """
        :return: list all resource in system machine
        """
        return self.visa_rm.list_resource()

    def open_resource(self, resource):
        """Open VISA resource.
        if resource not operate raise error
        :param resource: resource name
        :return: session
        """
        self.session = self.visa_rm.open_resource(resource)

    def get_id(self) -> str:
        """
        Information from Equipment
        :return: IDN Manufacturer, model, serial_number
        """
        return self.query('*IDN?')

    def clear_status(self) -> None:
        """
        clear status on session
        :return: None
        """
        self.write("*CLS")

    def operation_complete(self) -> str:
        """
        Returns the integer value “1” when all pending operations are complete.
        :return: 1|0
        """
        res = self.query("*OPC?")
        return res

    def reset_instr(self) -> None:
        """
        reset_instr
        :return: None
        """
        self.session.query("*RST")

    def disconnect(self) -> None:
        """
        disconnect
        :return: close session
        """
        self.session.close()

    def read(self, termination=None, encoding=None):
        """
        read session operate on time
        :param termination: \r\n
        :param encoding: default utf-8
        :return: str from command(message)
        """
        return self.session.read()

    def write(self, message: str, termination=None, encoding=None) -> None:
        """

        :param message: str optional command from manuel command from model for example model[model_query]
        :param termination: \r\n
        :param encoding: default utf-8
        :return: None
        """
        self.session.write(message, termination, encoding)

    def query(self, message: str, delay: int = 0) -> str:
        """

        :param message: str optional command from manuel command from model
        :param delay: sec delay time sec
        :return: str from command(message)
        """
        return self.session.query(message, delay)

