# OpenStudy

A local command-line runner for small Python programming exercises stored as JSON.

## Run
```bash
python -m openstudy.cli list
python -m openstudy.cli run exercises/echo.json solution.py
```

A solution is a Python file that reads standard input and writes expected output to standard output.

## Exercise format
See `exercises/echo.json`.

## Tests
```bash
python -m unittest discover -s tests -v
```

## Security warning
The runner starts submitted code in a subprocess with a timeout, but this is **not a secure sandbox**. It does not safely isolate malicious code. Use only your own trusted code on your own machine. Never expose this runner as a public code-execution service.
