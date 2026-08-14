class Memory:
    SIZE = 256

    def __init__(self):
        self.data = [0] * self.SIZE

    def read(self, address):
        self._validate_address(address)
        return self.data[address]

    def write(self, address, value):
        self._validate_address(address)
        self.data[address] = value & 0xFF

    def load(self, program, start_address=0):
        for offset, value in enumerate(program):
            self.write(start_address + offset, value)

    def dump(self, start=0, end=32):
        return self.data[start:end]

    def _validate_address(self, address):
        if not 0 <= address < self.SIZE:
            raise ValueError(f"Memory address out of range: {address}")
