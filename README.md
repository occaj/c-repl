© 2025 Jacco van der Have  
Documentation licensed under **GNU FDL 1.3**  
**NO WARRANTY**, use at your own risk

# C-REPL v1.0.0

Licensed under **GPL v3** (code) / **FDL 1.3** (documentation)  
**NO WARRANTY**, use at your own risk

---

## Overview
C-REPL is a **Python-based C Read-Eval-Print Loop (REPL)**.  
It allows you to write and run **C code interactively**, compile it on the fly, and see the results immediately.

---

## Features
- Interactive C coding
- Live compilation using `gcc`
- Save sessions to file
- Define macros, insert lines, and include headers dynamically
- Clean workspace for fresh code

---

## Installation
1. Make sure you have **Python 3** and **GCC** installed.
2. Clone or download the repository.
3. Run the REPL with:
   ```bash
   python3 src/c-repl.py
   ```

---

## Usage
- Start typing C commands at the `C>` prompt.
- **Commands:**
  - `run` → compile and execute
  - `save <filename>` → save current session
  - `define <macro>` → insert a macro definition
  - `insertline <line> <code>` → insert code at specific line
  - `include <header>` → add a header include
  - `delline <line>` → delete specific line
  - `cat` → display current code
  - `clean` → clear code buffer and reset to default headers
  - `exit` → quit REPL

- Example session (see `examples/demo_session.txt`):
  ```
  C> printf("Hello World!\n");
  C> run
  Hello World!
  ```

---

## Examples
Check the `examples/` folder for ready-to-run code:
- `hello_world.c` → simple Hello World program
- `math_example.c` → demonstrates math functions
- `demo_session.txt` → shows typical REPL usage

---

## License
- Code: **GPL v3**  
- Documentation: **FDL 1.3**  
- **No warranty**. Use at your own risk.
