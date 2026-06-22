# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A minimal Python utility project. Currently contains a single module with an `add()` function that includes logging (console + file) and type validation.

## Running

```bash
# Run the module directly (executes inline test cases)
python test.py
```

There is no test framework, build step, or package manager configured. Tests are inline in the `if __name__ == "__main__"` block.

## Architecture

- `test.py` — Single-module project. Configures a `logging.Logger` with both `StreamHandler` (console) and `FileHandler` (`test.log`, UTF-8). The `add(a, b)` function validates that both arguments are `int` or `float`, raises `TypeError` otherwise, logs the call at `INFO` level, and returns the sum.
- `test.log` — Log output file generated at runtime. Appended to on each run (not rotated).
