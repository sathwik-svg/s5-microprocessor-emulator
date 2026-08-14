from .memory import Memory


class CPU:
    REGISTER_NAMES = ("A", "B", "C", "D")

    def __init__(self):
        self.registers = {name: 0 for name in self.REGISTER_NAMES}
        self.memory = Memory()

        self.pc = 0
        self.sp = 0xFF

        self.zero_flag = False
        self.carry_flag = False
        self.negative_flag = False

        self.halted = False
        self.cycles = 0

    def reset(self):
        self.registers = {name: 0 for name in self.REGISTER_NAMES}
        self.memory = Memory()

        self.pc = 0
        self.sp = 0xFF

        self.zero_flag = False
        self.carry_flag = False
        self.negative_flag = False

        self.halted = False
        self.cycles = 0

    def set_register(self, name, value):
        name = name.upper()

        if name not in self.REGISTER_NAMES:
            raise ValueError(f"Unknown register: {name}")

        self.registers[name] = value & 0xFF
        self._update_zero_negative_flags(self.registers[name])

    def get_register(self, name):
        name = name.upper()

        if name not in self.REGISTER_NAMES:
            raise ValueError(f"Unknown register: {name}")

        return self.registers[name]

    def add(self, register, value):
        register = register.upper()
        current = self.get_register(register)
        result = current + value

        self.carry_flag = result > 0xFF
        self.registers[register] = result & 0xFF

        self._update_zero_negative_flags(self.registers[register])

    def sub(self, register, value):
        register = register.upper()
        current = self.get_register(register)
        result = current - value

        self.carry_flag = result < 0
        self.registers[register] = result & 0xFF

        self._update_zero_negative_flags(self.registers[register])

    def push(self, value):
        if self.sp < 0:
            raise RuntimeError("Stack overflow")

        self.memory.write(self.sp, value)
        self.sp -= 1

    def pop(self):
        if self.sp >= 0xFF:
            raise RuntimeError("Stack underflow")

        self.sp += 1
        return self.memory.read(self.sp)

    def _update_zero_negative_flags(self, value):
        self.zero_flag = value == 0
        self.negative_flag = bool(value & 0x80)

    def state(self):
        return {
            "registers": dict(self.registers),
            "PC": self.pc,
            "SP": self.sp,
            "flags": {
                "Z": self.zero_flag,
                "C": self.carry_flag,
                "N": self.negative_flag,
            },
            "halted": self.halted,
            "cycles": self.cycles,
        }

    def __repr__(self):
        return (
            f"CPU(A={self.registers['A']:02X}, "
            f"B={self.registers['B']:02X}, "
            f"C={self.registers['C']:02X}, "
            f"D={self.registers['D']:02X}, "
            f"PC={self.pc:02X}, "
            f"SP={self.sp:02X}, "
            f"Z={int(self.zero_flag)}, "
            f"C={int(self.carry_flag)}, "
            f"N={int(self.negative_flag)})"
        )
