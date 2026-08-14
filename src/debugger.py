from .assembler import Assembler, AssemblyError
from .emulator import Emulator


class Debugger:
    def __init__(self):
        self.emulator = Emulator()
        self.assembler = Assembler()

    def load_file(self, filename):
        try:
            program = self.assembler.assemble_file(filename)
            self.emulator.load_program(program)

            print(f"Loaded {len(program)} bytes from {filename}")
            print(f"Starting PC: {self.emulator.cpu.pc:02X}")

        except (OSError, AssemblyError) as exc:
            print(f"Error: {exc}")

    def run(self):
        try:
            self.emulator.run()
            print("Program halted.")
        except RuntimeError as exc:
            print(f"Runtime error: {exc}")

        self.show_status()

    def step(self):
        if self.emulator.cpu.halted:
            print("CPU is already halted.")
            return

        try:
            self.emulator.step()
            self.show_status()
        except (ValueError, RuntimeError) as exc:
            print(f"Execution error: {exc}")

    def show_registers(self):
        cpu = self.emulator.cpu

        print("\nREGISTERS")
        print("-" * 30)

        for name, value in cpu.registers.items():
            print(f"{name}: 0x{value:02X} ({value})")

        print(f"PC: 0x{cpu.pc:02X}")
        print(f"SP: 0x{cpu.sp:02X}")

        print("\nFLAGS")
        print("-" * 30)
        print(f"Zero     : {int(cpu.zero_flag)}")
        print(f"Carry    : {int(cpu.carry_flag)}")
        print(f"Negative : {int(cpu.negative_flag)}")

    def show_memory(self, start=0, end=32):
        memory = self.emulator.cpu.memory

        print(f"\nMEMORY 0x{start:02X} - 0x{end - 1:02X}")
        print("-" * 50)

        for address in range(start, end, 16):
            values = []

            for offset in range(16):
                current = address + offset

                if current < end:
                    values.append(
                        f"{memory.read(current):02X}"
                    )

            print(f"{address:02X}: {' '.join(values)}")

    def show_status(self):
        cpu = self.emulator.cpu

        print("\nCPU STATUS")
        print("-" * 30)
        print(f"PC     : 0x{cpu.pc:02X}")
        print(f"SP     : 0x{cpu.sp:02X}")
        print(f"Cycles : {cpu.cycles}")
        print(f"Halted : {cpu.halted}")

    def reset(self):
        self.emulator.cpu.reset()
        print("CPU reset.")

    def help(self):
        print("""
S5 MICROPROCESSOR DEBUGGER

Commands:

  run
      Execute the program until HLT.

  step
      Execute one instruction.

  registers
      Display CPU registers and flags.

  memory [start] [end]
      Display memory.

  status
      Display CPU status.

  reset
      Reset the CPU.

  help
      Show this help message.

  quit
      Exit debugger.
""")

    def shell(self):
        print("=" * 50)
        print("S5 MICROPROCESSOR EMULATOR DEBUGGER")
        print("=" * 50)

        self.help()

        while True:
            try:
                command = input("\ns5> ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nExiting debugger.")
                break

            if not command:
                continue

            parts = command.split()
            action = parts[0].lower()

            if action == "run":
                self.run()

            elif action == "step":
                self.step()

            elif action == "registers":
                self.show_registers()

            elif action == "memory":
                try:
                    start = int(parts[1], 0) if len(parts) > 1 else 0
                    end = int(parts[2], 0) if len(parts) > 2 else start + 32

                    if not 0 <= start < 256:
                        raise ValueError

                    if not 0 < end <= 256:
                        raise ValueError

                    if start >= end:
                        raise ValueError

                    self.show_memory(start, end)

                except ValueError:
                    print("Usage: memory <start> <end>")

            elif action == "status":
                self.show_status()

            elif action == "reset":
                self.reset()

            elif action == "help":
                self.help()

            elif action in {"quit", "exit"}:
                print("Goodbye.")
                break

            else:
                print(
                    f"Unknown command: {action}. "
                    "Type 'help' for commands."
                )


def main():
    debugger = Debugger()

    if __import__("sys").argv[1:]:
        debugger.load_file(__import__("sys").argv[1])

    debugger.shell()


if __name__ == "__main__":
    main()
