import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from flask import Flask, jsonify, render_template, request

from src.assembler import Assembler, AssemblyError
from src.emulator import Emulator

app = Flask(__name__)

assembler = Assembler()
emulator = Emulator()


DEFAULT_PROGRAM = """; S5 Microprocessor Demo

MOV A, 10
ADD A, 20
STORE A, 100
MOV A, 0
LOAD A, 100
HLT
"""


def cpu_state():
    cpu = emulator.cpu

    return {
        "registers": cpu.registers,
        "pc": cpu.pc,
        "sp": cpu.sp,
        "flags": {
            "zero": cpu.zero_flag,
            "carry": cpu.carry_flag,
            "negative": cpu.negative_flag,
        },
        "halted": cpu.halted,
        "cycles": cpu.cycles,
        "memory": cpu.memory.dump(0, 64),
    }


@app.route("/")
def index():
    return render_template("index.html", program=DEFAULT_PROGRAM)


@app.post("/api/load")
def load_program():
    data = request.get_json(silent=True) or {}
    source = data.get("program", "")

    if not source.strip():
        return jsonify({"error": "Assembly program is empty"}), 400

    try:
        machine_code = assembler.assemble(source)
        emulator.load_program(machine_code)

        return jsonify({
            "message": "Program assembled and loaded",
            "bytes": len(machine_code),
            "state": cpu_state(),
        })

    except AssemblyError as exc:
        return jsonify({"error": str(exc)}), 400


@app.post("/api/step")
def step():
    if emulator.cpu.halted:
        return jsonify({
            "message": "CPU already halted",
            "state": cpu_state(),
        })

    try:
        emulator.step()

        return jsonify({
            "message": "Instruction executed",
            "state": cpu_state(),
        })

    except (ValueError, RuntimeError) as exc:
        return jsonify({"error": str(exc)}), 400


@app.post("/api/run")
def run():
    try:
        emulator.run(max_cycles=1000)

        return jsonify({
            "message": "Program halted",
            "state": cpu_state(),
        })

    except RuntimeError as exc:
        return jsonify({"error": str(exc)}), 400


@app.post("/api/reset")
def reset():
    emulator.cpu.reset()

    return jsonify({
        "message": "CPU reset",
        "state": cpu_state(),
    })


@app.get("/api/state")
def state():
    return jsonify(cpu_state())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
