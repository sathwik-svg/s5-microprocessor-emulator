from .cpu import CPU
from .instructions import InstructionExecutor, InstructionSet


class Emulator:
    def __init__(self):
        self.cpu = CPU()
        self.executor = InstructionExecutor(self.cpu)

    def load_program(self, program, start_address=0):
        self.cpu.reset()
        self.cpu.memory.load(program, start_address)
        self.cpu.pc = start_address

    def step(self):
        if self.cpu.halted:
            return

        opcode = self.cpu.memory.read(self.cpu.pc)
        self.cpu.pc += 1

        if opcode == InstructionSet.OPCODES["MOV"]:
            register = self._read_register()
            value = self._read_byte()
            self.executor.execute(opcode, (register, value))

        elif opcode == InstructionSet.OPCODES["LOAD"]:
            register = self._read_register()
            address = self._read_byte()
            self.executor.execute(opcode, (register, address))

        elif opcode == InstructionSet.OPCODES["STORE"]:
            register = self._read_register()
            address = self._read_byte()
            self.executor.execute(opcode, (register, address))

        elif opcode == InstructionSet.OPCODES["ADD"]:
            register = self._read_register()
            value = self._read_byte()
            self.executor.execute(opcode, (register, value))

        elif opcode == InstructionSet.OPCODES["SUB"]:
            register = self._read_register()
            value = self._read_byte()
            self.executor.execute(opcode, (register, value))

        elif opcode == InstructionSet.OPCODES["INC"]:
            register = self._read_register()
            self.executor.execute(opcode, (register,))

        elif opcode == InstructionSet.OPCODES["DEC"]:
            register = self._read_register()
            self.executor.execute(opcode, (register,))

        elif opcode == InstructionSet.OPCODES["JMP"]:
            address = self._read_byte()
            self.executor.execute(opcode, (address,))

        elif opcode == InstructionSet.OPCODES["JZ"]:
            address = self._read_byte()
            self.executor.execute(opcode, (address,))

        elif opcode == InstructionSet.OPCODES["JNZ"]:
            address = self._read_byte()
            self.executor.execute(opcode, (address,))

        elif opcode == InstructionSet.OPCODES["PUSH"]:
            register = self._read_register()
            self.executor.execute(opcode, (register,))

        elif opcode == InstructionSet.OPCODES["POP"]:
            register = self._read_register()
            self.executor.execute(opcode, (register,))

        elif opcode == InstructionSet.OPCODES["CALL"]:
            address = self._read_byte()
            self.executor.execute(opcode, (address,))

        elif opcode == InstructionSet.OPCODES["RET"]:
            self.executor.execute(opcode, ())

        elif opcode == InstructionSet.OPCODES["HLT"]:
            self.executor.execute(opcode, ())

        else:
            raise ValueError(f"Unknown opcode: {opcode:#04x}")

    def run(self, max_cycles=1000):
        while not self.cpu.halted and self.cpu.cycles < max_cycles:
            self.step()

        if not self.cpu.halted:
            raise RuntimeError("Program exceeded maximum cycle limit")

    def _read_byte(self):
        value = self.cpu.memory.read(self.cpu.pc)
        self.cpu.pc += 1
        return value

    def _read_register(self):
        code = self._read_byte()

        registers = {
            0x00: "A",
            0x01: "B",
            0x02: "C",
            0x03: "D",
        }

        if code not in registers:
            raise ValueError(f"Invalid register code: {code:#04x}")

        return registers[code]
