from src.cpu import CPU
from src.memory import Memory


def test_cpu_initial_state():
    cpu = CPU()

    assert cpu.get_register("A") == 0
    assert cpu.get_register("B") == 0
    assert cpu.pc == 0
    assert cpu.sp == 0xFF
    assert cpu.halted is False


def test_register_is_8_bit():
    cpu = CPU()

    cpu.set_register("A", 0x1FF)

    assert cpu.get_register("A") == 0xFF


def test_addition():
    cpu = CPU()

    cpu.set_register("A", 10)
    cpu.add("A", 20)

    assert cpu.get_register("A") == 30


def test_addition_carry():
    cpu = CPU()

    cpu.set_register("A", 250)
    cpu.add("A", 10)

    assert cpu.get_register("A") == 4
    assert cpu.carry_flag is True


def test_subtraction():
    cpu = CPU()

    cpu.set_register("A", 20)
    cpu.sub("A", 5)

    assert cpu.get_register("A") == 15


def test_zero_flag():
    cpu = CPU()

    cpu.set_register("A", 0)

    assert cpu.zero_flag is True


def test_memory():
    memory = Memory()

    memory.write(10, 123)

    assert memory.read(10) == 123


def test_memory_is_8_bit():
    memory = Memory()

    memory.write(10, 300)

    assert memory.read(10) == 44
