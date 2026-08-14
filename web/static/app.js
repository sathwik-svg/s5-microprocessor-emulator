async function api(url, options = {}) {
    const response = await fetch(url, {
        headers: {
            "Content-Type": "application/json"
        },
        ...options
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error || "Request failed");
    }

    return data;
}


function updateUI(state) {
    for (const register of ["A", "B", "C", "D"]) {
        document.getElementById(`reg-${register}`).textContent =
            state.registers[register].toString(16).padStart(2, "0").toUpperCase();
    }

    document.getElementById("pc").textContent =
        state.pc.toString(16).padStart(2, "0").toUpperCase();

    document.getElementById("sp").textContent =
        state.sp.toString(16).padStart(2, "0").toUpperCase();

    document.getElementById("cycles").textContent = state.cycles;

    document.getElementById("flag-zero").textContent =
        state.flags.zero ? "1" : "0";

    document.getElementById("flag-carry").textContent =
        state.flags.carry ? "1" : "0";

    document.getElementById("flag-negative").textContent =
        state.flags.negative ? "1" : "0";

    document.getElementById("status").textContent =
        state.halted ? "HALTED" : "RUNNING";

    renderMemory(state.memory);
}


function renderMemory(memory) {
    const container = document.getElementById("memory");

    container.innerHTML = "";

    memory.forEach((value, address) => {
        const cell = document.createElement("div");
        cell.className = "memory-cell";

        cell.innerHTML = `
            <span class="memory-address">
                ${address.toString(16).padStart(2, "0").toUpperCase()}
            </span>
            ${value.toString(16).padStart(2, "0").toUpperCase()}
        `;

        container.appendChild(cell);
    });
}


function showMessage(message) {
    document.getElementById("message").textContent = message;
}


async function loadProgram() {
    try {
        const program = document.getElementById("program").value;

        const data = await api("/api/load", {
            method: "POST",
            body: JSON.stringify({ program })
        });

        updateUI(data.state);
        showMessage(`${data.bytes} machine-code bytes loaded.`);

    } catch (error) {
        showMessage(`Error: ${error.message}`);
    }
}


async function stepCPU() {
    try {
        const data = await api("/api/step", {
            method: "POST"
        });

        updateUI(data.state);
        showMessage(data.message);

    } catch (error) {
        showMessage(`Error: ${error.message}`);
    }
}


async function runCPU() {
    try {
        const data = await api("/api/run", {
            method: "POST"
        });

        updateUI(data.state);
        showMessage(data.message);

    } catch (error) {
        showMessage(`Error: ${error.message}`);
    }
}


async function resetCPU() {
    try {
        const data = await api("/api/reset", {
            method: "POST"
        });

        updateUI(data.state);
        showMessage(data.message);

    } catch (error) {
        showMessage(`Error: ${error.message}`);
    }
}


async function initialize() {
    try {
        const data = await api("/api/state");
        updateUI(data);
    } catch (error) {
        showMessage(error.message);
    }
}


initialize();
