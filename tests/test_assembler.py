import pytest

from src.assembler import Assembler, AssemblyError
from src.instructions import InstructionSet


def test_assemble_mov():
    assembler = Assembler()

    program = assembler.assemble("MOV A, 10")

    assert program == [
        InstructionSet.OPCODES["MOV"],
        0x00,
        10,
    ]


def test_assemble_multiple_instructions():
    assembler = Assembler()

    source = """
    MOV A, 10
    ADD A, 20
    HLT
    """

    program = assembler.assemble(source)

    assert program == [
        InstructionSet.OPCODES["MOV"], 0x00, 10,
        InstructionSet.OPCODES["ADD"], 0x00, 20,
        InstructionSet.OPCODES["HLT"],
    ]


def test_comments_are_ignored():
    assembler = Assembler()

    source = """
    ; comment
    MOV A, 42 ; inline comment
    HLT
    """

    program = assembler.assemble(source)

    assert program == [
        InstructionSet.OPCODES["MOV"], 0x00, 42,
        InstructionSet.OPCODES["HLT"],
    ]


def test_hex_number():
    assembler = Assembler()

    program = assembler.assemble("MOV A, 0x2A")

    assert program == [
        InstructionSet.OPCODES["MOV"],
        0x00,
        42,
    ]


def test_binary_number():
    assembler = Assembler()

    program = assembler.assemble("MOV A, 0b101010")

    assert program == [
        InstructionSet.OPCODES["MOV"],
        0x00,
        42,
    ]


def test_invalid_register():
    assembler = Assembler()

    with pytest.raises(AssemblyError):
        assembler.assemble("MOV X, 10")


def test_invalid_instruction():
    assembler = Assembler()

    with pytest.raises(AssemblyError):
        assembler.assemble("MAGIC A, 10")


def test_invalid_value():
    assembler = Assembler()

    with pytest.raises(AssemblyError):
        assembler.assemble("MOV A, 300")


def test_wrong_operand_count():
    assembler = Assembler()

    with pytest.raises(AssemblyError):
        assembler.assemble("MOV A")


def test_hlt():
    assembler = Assembler()

    program = assembler.assemble("HLT")

    assert program == [InstructionSet.OPCODES["HLT"]]
