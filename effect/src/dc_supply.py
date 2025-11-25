"""
Support Netbooter connect with telnet
need initial with ipaddress by host and port
option login after connect to ip port
 - login
autor: nsrisu
"""

from instrument.telnet_conn_interface import TelnetConn
import telnetlib


class NetBooter(TelnetConn):

    def __init__(self, **kwargs):
        super().__init__(self, **kwargs)
        if self.status != "opened":
            self.open()

    def open(self, login: bool = True):
        if self.status != "opened":
            self.name = telnetlib.Telnet(self.host, self.port)
            if login:
                self.name.read_until(b"Username: ")
                self.name.write(self.user + "\r\n")
                self.name.read_until(b"ssword: ")
                self.name.write(self.password + "\r\n")
                self.name.read_until(b"OK")
            self.status = "opened"
            self.recbuf = ""
        else:
            return 0

    def login_on(self, user : str = "admin", pw: str = "admin") -> None:
        """
        login on netbooter Client
        :param user: admin by default
        :param pw: admin by default
        :return: None
        """
        id_byte = memoryview(user.encode('ascii')).tobytes()
        pw_byte = memoryview(pw.encode('ascii')).tobytes()

        self.name.read_until(b"Username: ")
        self.name.write(id_byte + b"\r\n")
        self.name.read_until(b"ssword: ")
        self.name.write(pw_byte + b"\r\n")
        self.name.read_until(b"OK")

    def outlet_status(self):
        """
        Displays power outlet status
        """
        return self.send(command="pshow")

    def reboots_power(self, slot: str, delay: str = 0) -> None:
        """
        Reboots power outlet n
        :param delay: reboot with delay s seconds.
        :param slot: slot on netbooter output channel
        :return: None
        """
        self.send(command=f"rb {slot} {delay}")

    def set_power_all(self, ops) -> None:
        """
        :param ops: operate 1 for on 0 for off
        :return: None
        """
        self.send(command=f"ps {ops}")

    def set_power_slot(self, slot: str, delay: str = 0) -> None:
        """

        :param delay: secs delay on time
        :param slot: slot on netbooter output channel
        :return:
        """
        self.send(command=f"psetd {slot} {delay}")

