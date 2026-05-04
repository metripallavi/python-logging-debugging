# Python Logging & Debugging

This repository contains small, focused examples for learning **Python logging** and **basic debugging** using both the standard `logging` module and the `loguru` library.

## What’s inside

- `logs.py`  
  Basic logging with **Loguru**: logging to console and to a file with rotation and retention.

- `logging.exceptions.py`   
  Logging exceptions with Loguru, including how to record errors while keeping the program running.

- `std_logs.py`  
  Basic logging with Python’s built‑in `logging` module: log levels (DEBUG, INFO, WARNING, ERROR, CRITICAL) and console output.

- `std_logs_file.py`  
  Using the standard `logging` module to write logs to a file (`std_app.log`) with a custom format.

- `debug_traceback.py`  
  Simple debugging example: reading a file with logging and `try/except`, showing how logs help when a file is missing vs when it exists.

- `data.txt`  
  Sample input file used by `debug_traceback.py` to demonstrate successful file reads.

## Topics covered

- Difference between `print` and structured logging  
- Log levels and how `level=` filters messages  
- Logging to console vs logging to files  
- Log rotation and retention with Loguru  
- Logging exceptions and error messages  
- Using logging to understand control flow while debugging

## How to run

1. Create and activate a virtual environment 
2. Install dependencies:

   ```bash
   pip install loguru
   ```

3. Run any example, for example:

   ```bash
   python logs.py
   python std_logs.py
   python debug_traceback.py
   ```
