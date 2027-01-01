# Python Desktop Calculator

A lightweight desktop calculator built with Python and Tkinter.

## Features

- Addition, subtraction, multiplication and division.
- Parentheses, unary signs, modulo, floor division and powers.
- Safe arithmetic expression parsing with Python's AST module.
- Input length, expression complexity and numeric-result limits.
- No use of `eval()` or arbitrary Python execution.

## Requirements

- Python 3.10+
- Tkinter

## Run

```bash
python 001_hesap_makinesi.py
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Security

Only numeric constants and explicitly supported arithmetic operators are accepted. Function calls, attribute access, imports and other Python syntax are rejected.

## License

MIT. See [LICENSE](LICENSE).
