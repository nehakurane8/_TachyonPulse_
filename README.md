TachyonPulse

TachyonPulse is a Python-based process profiling project focused on collecting stack traces from running Python processes.

Project Overview

The project includes tools for attaching to Python processes and collecting stack trace information in different formats.

Features

- Normal process attachment
- Async-aware stack trace capture
- JSONL trace collection
- Text-based stack dump output
- Capture verification scripts

Project Structure

_TachyonPulse_/
│
├── profiler/
│   ├── COMMAND.md
│   ├── dummy_target.py
│   └── verify_capture.py
│
├── stack_trace_collection/
│   ├── stack_collector.py
│   └── README.md
│
├── captures/
├── collected_traces/
├── COMMAND.md
├── dummy_target.py
├── verify_capture.py
├── README.md
└── requirements.txt

Technologies

- Python
- JSONL
- PowerShell
- Git and GitHub

Verification

Run the capture verification script:

py -3.15 profiler\verify_capture.py

Author
Neha Kurane