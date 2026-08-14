class InstructionSet:
    OPCODES = {
        "MOV": 0x01,
        "LOAD": 0x02,
        "STORE": 0x03,
        "ADD": 0x04,
        "SUB": 0x05,
        "INC": 0x06,
        "DEC": 0x07,
        "JMP": 0x08,
        "JZ": 0x09,
        "JNZ": 0x0A,
        "PUSH": 0x0B,
        "POP": 0x0C,
        "CALL": 0x0D,
        "RET": 0x0E,
        "HLT": 0xFF,
    }

    REGISTER_CODES = {
        "A": 0x00,
        "B": 0x01,
        "C": 0x02,
        "D": 0x03,
    }


class InstructionExecutor:
    def __init__(self, cpu):
        self.cpu = cpu

    def execute(self, opcode, operands):
        if opcode == InstructionSet.OPCODES["MOV"]:
            register, value = operands
            self.cpu.set_register(register, value)

        elif opcode == InstructionSet.OPCODES["LOAD"]:
            register, address = operands
            self.cpu.set_register(
                register,
                self.cpu.memory.read(address)
            )

        elif opcode == InstructionSet.OPCODES["STORE"]:
            register, address = operands
            self.cpu.memory.write(
                address,
                self.cpu.get_register(register)
            )

        elif opcode == InstructionSet.OPCODES["ADD"]:
            register, value = operands
            self.cpu.add(register, value)

        elif opcode == InstructionSet.OPCODES["SUB"]:
            register, value = operands
            self.cpu.sub(register, value)

        elif opcode == InstructionSet.OPCODES["INC"]:
            register = operands[0]
            self.cpu.add(register, 1)

        elif opcode == InstructionSet.OPCODES["DEC"]:
            register = operands[0]
            self.cpu.sub(register, 1)

        elif opcode == InstructionSet.OPCODES["JMP"]:
            self.cpu.pc = operands[0]

        elif opcode == InstructionSet.OPCODES["JZ"]:
            if self.cpu.zero_flag:
                self.cpu.pc = operands[0]

        elif opcode == InstructionSet.OPCODES["JNZ"]:
            if not self.cpu.zero_flag:
                self.cpu.pc = operands[0]

        elif opcode == InstructionSet.OPCODES["PUSH"]:
            register = operands[0]
            self.cpu.push(self.cpu.get_register(register))

        elif opcode == InstructionSet.OPCODES["POP"]:
            register = operands[0]
            self.cpu.set_register(register, self.cpu.pop())

        elif opcode == InstructionSet.OPCODES["CALL"]:
            address = operands[0]

            return_address = self.cpu.pc
            self.cpu.push(return_address)

            self.cpu.pc = address

        elif opcode == InstructionSet.OPCODES["RET"]:
            self.cpu.pc = self.cpu.pop()

        elif opcode == InstructionSet.OPCODES["HLT"]:
            self.cpu.halted = True

        else:
            raise ValueError(f"Unknown opcode: {opcode:#04x}")

        self.cpu.cycles += 1
