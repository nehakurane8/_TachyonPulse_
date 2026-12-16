# TachyonPulse

TachyonPulse is a Python-based tool designed to collect stack traces from running Python processes.

## Project Overview

The project focuses on capturing and verifying stack trace information from running Python processes. It supports normal process attachment and async-aware stack trace collection.

## Features

- Normal process attachment
- Async-aware stack trace capture
- JSONL trace collection
- Text-based stack dumps
- Capture verification
- Stack trace collection in JSON and TXT formats
- Invalid Process ID error handling

## Project Structure

```text
_TachyonPulse_/
│
├── profiler/
│   ├── COMMAND.md
│   ├── dummy_target.py
│   └── verify_capture.py
│
├── stack_trace_collection/
│   ├── __init__.py
│   ├── README.md
│   └── stack_collector.py
│
├── README.md
└── requirements.txt
```

## Requirements

- Python 3.15
- Windows or a compatible Python environment

No external dependencies are required for the stack trace collection module. It uses Python standard library modules.

## How to Run

Start the dummy target process:

```powershell
py -3.15 profiler\dummy_target.py
```

Open another terminal and run the stack trace collector using the target Process ID:

```powershell
py -3.15 stack_trace_collection\stack_collector.py --pid <PID>
```

Replace `<PID>` with the actual Process ID displayed by the dummy target.

## Verification

Run the capture verification script:

```powershell
py -3.15 profiler\verify_capture.py
```

The verification checks normal attach capture, async-aware capture, and TXT stack dump generation.

## Output

The stack trace collector generates:

- TXT file containing stack trace information.
- JSON file containing structured stack trace data.

Generated files are stored in the `collected_traces` directory.

## Project Module

**Member 4 – Stack Trace Collection / Capture Developer** 
