import telnetlib
import subprocess
import sys
import time


class TelnetConn:
    def __init__(self, name, host: str, user, password, port: int = 23):
        self.name = name
        self.status = "closed"
        self.user = user
        self.password = password
        self.host = host
        self.port = port
        self.recbuf = ""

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

    def send(self, command: str) -> None:
        self.name.write(command)
        # self.recbuf = self.name.read_until(expectphrase, timeout)

    def read_wait(self, expectphrase: str = '>', timeout: int = 0):
        time.sleep(1)
        self.recbuf = self.name.read_until(expectphrase, timeout=timeout)
        return self.recbuf

    def read_all_once_eof(self) -> str:
        self.recbuf = self.name.read_all()
        return self.recbuf

    def write_read_no_prompt(self, command: str) -> None:
        self.name.write(command)
        time.sleep(2)
        self.recbuf = self.name.read_very_eager()

    def close(self) -> None:
        self.name.write("exit\r\n")
        self.name.close()
        self.status = "closed"


class TelnetConnStandalone:
    def __init__(self, host: str, port: int = 23):
        self.status = "closed"
        self.host = host
        self.port = port
        self.session = None
        self.recbuf = ""

    def open(self, login: bool = True):
        self.session = telnetlib.Telnet(self.host, self.port)
        self.write_read_no_prompt(command='\r')
        print(self.recbuf)

    def write_read_no_prompt(self, command: str) -> None:
        self.session.write(command)
        time.sleep(2)
        self.recbuf = self.session.read_very_eager()




