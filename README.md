# Logic Synthesis of Hash Generator (FPGA Mapping)

> **Computer-Aided Design of Digital Systems (CAD) – University of Tehran – Department of Electrical & Computer Engineering**

![Language](https://img.shields.io/badge/Language-Verilog-orange) ![Auxiliary](https://img.shields.io/badge/Scripting-C++%20%7C%20Python-purple) ![Status](https://img.shields.io/badge/Status-Completed-success)

## 📌 Overview

This repository contains the **Structural Implementation and Logic Synthesis** of a Hash Generator System. This project was developed as the *Third Assignment* of the *Computer-Aided Design of Digital Systems (CAD)* course at the University of Tehran.

In this assignment, we **manually map** a simplified hash generator onto four **programmable logic cells (C1, C2, S1, S2)**. The design processes 8-bit words and exposes 32-bit input and output ports.

## 🎯 Project Objectives

- ✅ Map combinational and sequential logic onto four programmable cell types.
- ✅ Implement a 32-bit interface with four 8-bit state registers and a split multiplier.
- ✅ Compare the simulated output with all 64 reference results supplied for the assignment.

## 🧠 System Architecture & Modules

### 1️⃣ Programmable Logic Cells

The [cell library](Source/modules.v) provides the primitives used by the structural Verilog modules. The sequential blocks use S2, while S1 is available in the library. The [design sketches](Design) show how these cells implement gates, registers and arithmetic blocks.

| Cells | Role | Example |
| --- | --- | --- |
| C1 and C2 | Combinational selection and logic | [XOR gate](Source/CA3_xor.v) and [adder design](Design/Adder%20%26%20Multiplier.pdf) |
| S1 and S2 | Clocked storage with input selection | [Register](Source/CA3_reg.v) and [counter](Source/RND_counter.v) |

### 2️⃣ Control and Data Path

The [top module](Source/HG_top_module.v) connects the [controller](Source/HG_controller.v), [datapath](Source/HG_datapath.v) and [RND unit](Source/RND_top_module.v). The controller advances the round counter and signals completion through `done`. The datapath splits a 32-bit input into four bytes and uses the RND selector to choose one byte per round.

### 3️⃣ Arithmetic and Output

The [split multiplier](Source/HG_split_multiplier.v) multiplies the upper and lower four-bit halves of an eight-bit sum. The [output module](Source/HG_result.v) concatenates registers A, B, C and D into the 32-bit result. The [project report](Report/Report.pdf) illustrates the changes from the [first assignment](https://github.com/mragetsars/Hash-Generator-RTL-Design).

## 📂 Repository Structure

```text
Logic Synthesis of Hash Generator/
├── Description/
│   ├── CAD-CA3.pdf             # Assignment specification
│   ├── testcase.txt            # Input vectors
│   └── out_hw.txt              # Expected output for each input
├── Design/                     # Circuit diagrams and design slides
├── Source/
│   ├── modules.v               # C1, C2, S1 and S2 cell models
│   ├── CA3_*.v                 # Gates and registers
│   ├── RND_*.v                 # Selector and control logic
│   ├── HG_*.v                  # Structural datapath and top module
│   ├── tb_*.v                  # Verilog testbenches
│   └── *.cpp                   # Optional Windows cell counters
├── Project/
│   ├── CA3.mpf                 # ModelSim project
│   ├── k.mem                   # Round constants
│   └── verify.py               # Icarus Verilog regression runner
├── Report/
│   ├── Report.pdf              # Design and simulation report
│   ├── Report.docx             # Editable report
│   ├── TestBench Creator.py    # Python trace for the worked example
│   └── TestBench Results/      # ModelSim waveform captures
└── README.md
```

## 🛠️ Tools & Verification

* **HDL** — Verilog
* **Original simulation** — ModelSim
* **Automated checks** — Python 3.12 and Icarus Verilog 12.0 (`iverilog` and `vvp`)

From the repository root, run

```bash
python3 Project/verify.py
```

The [verification script](Project/verify.py) compiles and runs eleven supporting testbenches as smoke tests. It then runs [the top-level bench](Source/tb_HG_top_module.v) in a fresh simulation for each row of [testcase.txt](Description/testcase.txt). Each output must match the corresponding row of [out_hw.txt](Description/out_hw.txt). The final line of a successful run reads

```text
PASS tb_HG_top_module  64/64 reference outputs
```

The [original waveform](Report/TestBench%20Results/tb_top_module.png) shows the second test case, with input `df01f0b7` and output `405e5ecf`. To inspect the same example round by round, run

```bash
python3 "Report/TestBench Creator.py"
```

For ModelSim, use `Project/` as the working directory so the simulator finds `k.mem`. Open [CA3.mpf](Project/CA3.mpf), compile the sources and simulate `work.tb_HG_top_module`. The Windows accounting helpers are optional. Defining `CA3_COUNT_CELLS` enables the original calls to the three counter programs built from the C++ sources. The automated tests leave that option disabled.

The [original submission](https://github.com/mragetsars/Logic-Synthesis-of-Hash-Generator/tree/b53e6771075ed93ec5ac2bbc64156f7e8ddbd97c) preserves the files as submitted, before the simulator compatibility changes.

## 👥 Contributors

This project was developed as a team effort for the **CAD** course at the **University of Tehran**.

* **[Sadra Salehi](https://github.com/im-w)**
* **[Meraj Rastegar](https://github.com/mragetsars)**
