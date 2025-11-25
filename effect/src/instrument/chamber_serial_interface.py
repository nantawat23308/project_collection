import serial


class SrToChamber(serial.Serial):
    def read_env(self, command: str) -> str:
        comm = command.encode("ascii")
        self.write(comm)
        return self.read_until(b"\r").decode()

    def write_t_ramp(self, command: str) -> None:
        comm = memoryview(command.encode('ascii')).tobytes()
        self.write(comm)



