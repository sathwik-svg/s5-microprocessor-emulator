from src.emulator import Emulator
from src.instructions import InstructionSet


def test_mov_and_add():
    emulator = Emulator()

    program = [
        InstructionSet.OPCODES["MOV"], 0x00, 10,
        InstructionSet.OPCODES["ADD"], 0x00, 20,
        InstructionSet.OPCODES["HLT"],
    ]

    emulator.load_program(program)
    emulator.run()

    assert emulator.cpu.get_register("A") == 30
    assert emulator.cpu.halted is True


def test_store_and_load():
    emulator = Emulator()

    program = [
        InstructionSet.OPCODES["MOV"], 0x00, 42,
        InstructionSet.OPCODES["STORE"], 0x00, 100,
        InstructionSet.OPCODES["MOV"], 0x00, 0,
        InstructionSet.OPCODES["LOAD"], 0x00, 100,
        InstructionSet.OPCODES["HLT"],
    ]

    emulator.load_program(program)
    emulator.run()

    assert emulator.cpu.get_register("A") == 42
    assert emulator.cpu.memory.read(100) == 42


def test_increment():
    emulator = Emulator()

    program = [
        InstructionSet.OPCODES["MOV"], 0x00, 5,
        InstructionSet.OPCODES["INC"], 0x00,
        InstructionSet.OPCODES["HLT"],
    ]

    emulator.load_program(program)
    emulator.run()

    assert emulator.cpu.get_register("A") == 6


def test_decrement():
    emulator = Emulator()

    program = [
        InstructionSet.OPCODES["MOV"], 0x00, 5,
        InstructionSet.OPCODES["DEC"], 0x00,
        InstructionSet.OPCODES["HLT"],
    ]

    emulator.load_program(program)
    emulator.run()

    assert emulator.cpu.get_register("A") == 4


def test_push_and_pop():
    emulator = Emulator()

    program = [
        InstructionSet.OPCODES["MOV"], 0x00, 42,
        InstructionSet.OPCODES["PUSH"], 0x00,
        InstructionSet.OPCODES["MOV"], 0x00, 0,
        InstructionSet.OPCODES["POP"], 0x00,
        InstructionSet.OPCODES["HLT"],
    ]

    emulator.load_program(program)
    emulator.run()

    assert emulator.cpu.get_register("A") == 42


def test_call_and_return():
    emulator = Emulator()

    # 0: MOV A, 10
    # 3: CALL 8
    # 5: HLT
    # 6-7: unused
    # 8: INC A
    # 10: RET

    program = [
        InstructionSet.OPCODES["MOV"], 0x00, 10,
        InstructionSet.OPCODES["CALL"], 8,
        InstructionSet.OPCODES["HLT"],
        0,
        0,
        InstructionSet.OPCODES["INC"], 0x00,
        InstructionSet.OPCODES["RET"],
    ]

    emulator.load_program(program)
    emulator.run()

    assert emulator.cpu.get_register("A") == 11
    assert emulator.cpu.halted is True
