# S5 Microprocessor Emulator

> An interactive 8-bit microprocessor emulator demonstrating computer architecture, assembly language processing, CPU execution, memory management, stack operations, debugging, testing, and modern software engineering practices.

## 🚀 Live Demo

**Live Application:**  
https://tourmaline-choux-4d1d6c.netlify.app/

---

## 📌 Overview

S5 Microprocessor Emulator is a systems-oriented engineering project that simulates the core behaviour of a simple 8-bit processor.

The project combines low-level computer architecture concepts with modern development practices to create an interactive CPU laboratory.

Users can manually enter assembly instructions, load programs, execute them step-by-step or continuously, and observe CPU registers, flags, program counter, stack pointer, execution cycles, and memory.

---

## ✨ Key Features

- 🧠 Custom 8-bit CPU architecture
- 💻 Interactive assembly language editor
- ⚙️ Fetch → Decode → Execute simulation
- 📦 Machine-code instruction processing
- 🧮 CPU registers A, B, C and D
- 📍 Program Counter (PC)
- 📚 Stack Pointer (SP)
- 🧠 256-byte memory model
- 🚩 Zero, Carry and Negative flags
- ▶️ Step-by-step CPU execution
- ⚡ Full program execution
- 🔄 CPU reset functionality
- 🔢 Memory visualization
- 🔧 Stack operations
- 🔁 Subroutine support
- 🌐 Interactive browser-based interface
- 🐳 Docker-ready backend
- 🧪 Automated testing
- 🔄 GitHub Actions CI

---

## 🖥️ Live Interface

The web interface provides an interactive CPU control centre:

```text
                 S5 MICROPROCESSOR
                        │
                  ┌─────▼─────┐
                  │  CPU CORE │
                  └─────┬─────┘
                        │
        ┌───────────────┼────────────────┐
        ▼               ▼                ▼
    REGISTERS         MEMORY            STACK
   A B C D PC SP       256 B             SP
        │               │                │
        └───────────────┼────────────────┘
                        ▼
                     FLAGS
                  Z / C / N
