# C-REPL Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2025-08-30
### Added
- Initial release of C-REPL
- Interactive C REPL using Python 3
- On-the-fly compilation with GCC
- Save, define, insertline, include, delline, cat, run, clean, exit commands
- Examples folder with:
  - hello_world.c
  - math_example.c
  - demo_session.txt
- Documentation (README.md) under FDL 1.3
- LICENSE under GPL v3

### Fixed
- Fixed REPL bug with multiple run sessions appending incorrectly
- Ensured proper cleanup of temporary files after exit
- In README.md ./src/main.py instead of ./src/c-repl.py
### Notes
- No warranty provided; use at your own risk
- Code licensed under GPL v3, documentation under FDL 1.3
