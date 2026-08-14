from .instructions import InstructionSet


class AssemblyError(Exception):
    """Raised when an assembly program contains invalid syntax."""


class Assembler:
    def __init__(self):
        self.opcodes = InstructionSet.OPCODES
        self.registers = InstructionSet.REGISTER_CODES

    def assemble(self, source):
        machine_code = []

        for line_number, raw_line in enumerate(source.splitlines(), start=1):
            line = self._clean_line(raw_line)

            if not line:
                continue

            try:
                instruction = self._parse_line(line)
                machine_code.extend(instruction)
            except (ValueError, KeyError, IndexError) as exc:
                raise AssemblyError(
                    f"Line {line_number}: {raw_line.strip()} -> {exc}"
                ) from exc

        return machine_code

    def assemble_file(self, filename):
        with open(filename, "r", encoding="utf-8") as file:
            return self.assemble(file.read())

    def _clean_line(self, line):
        # Remove comments beginning with ';'
        line = line.split(";", 1)[0]
        return line.strip()

    def _parse_line(self, line):
        parts = line.replace(",", " ").split()

        if not parts:
            return []

        mnemonic = parts[0].upper()
        operands = parts[1:]

        if mnemonic not in self.opcodes:
            raise ValueError(f"Unknown instruction '{mnemonic}'")

        opcode = self.opcodes[mnemonic]

        if mnemonic == "HLT":
            self._require_operands(mnemonic, operands, 0)
            return [opcode]

        if mnemonic in {"INC", "DEC", "PUSH", "POP"}:
            self._require_operands(mnemonic, operands, 1)

            register = self._parse_register(operands[0])

            return [
                opcode,
                register,
            ]

        if mnemonic in {"JMP", "JZ", "JNZ", "CALL"}:
            self._require_operands(mnemonic, operands, 1)

            address = self._parse_number(operands[0])

            return [
                opcode,
                address,
            ]

        if mnemonic in {"MOV", "ADD", "SUB"}:
            self._require_operands(mnemonic, operands, 2)

            register = self._parse_register(operands[0])
            value = self._parse_number(operands[1])

            return [
                opcode,
                register,
                value,
            ]

        if mnemonic == "RET":
            self._require_operands(mnemonic, operands, 0)
            return [opcode]

        if mnemonic in {"LOAD", "STORE"}:
            self._require_operands(mnemonic, operands, 2)

            register = self._parse_register(operands[0])
            address = self._parse_number(operands[1])

            return [
                opcode,
                register,
                address,
            ]

        raise ValueError(f"Unsupported instruction '{mnemonic}'")

    def _parse_register(self, value):
        register = value.upper()

        if register not in self.registers:
            raise ValueError(f"Invalid register '{value}'")

        return self.registers[register]

    def _parse_number(self, value):
        try:
            # Supports decimal: 42
            # Supports hexadecimal: 0x2A
            # Supports binary: 0b101010
            number = int(value, 0)
        except ValueError:
            raise ValueError(f"Invalid number '{value}'")

        if not 0 <= number <= 255:
            raise ValueError(
                f"Value {number} outside 8-bit range (0-255)"
            )

        return number

    def _require_operands(self, mnemonic, operands, expected):
        if len(operands) != expected:
            raise ValueError(
                f"{mnemonic} expects {expected} operand(s), "
                f"got {len(operands)}"
            )
