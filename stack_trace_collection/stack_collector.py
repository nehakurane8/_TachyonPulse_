
import argparse
import subprocess
import sys
import json

from pathlib import Path
from datetime import datetime


class StackTraceCollector:

    def __init__(self):

        self.base_dir = Path(__file__).resolve().parents[1]

        self.output_dir = self.base_dir / "collected_traces"

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

    def collect_stack_trace(self, pid):

        if pid <= 0:
            raise ValueError("Invalid Process ID")

        command = [
            sys.executable,
            "-m",
            "profiling.sampling",
            "dump",
            "--all-threads",
            str(pid)
        ]

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode != 0:

            raise RuntimeError(
                result.stderr.strip()
                or "Stack trace collection failed"
            )

        if not result.stdout.strip():

            raise RuntimeError(
                "No stack trace data received"
            )

        return result.stdout

    def save_stack_trace(self, pid, stack_trace):

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        data = {
            "project": "TachyonPulse",
            "module": "Stack Trace Collection",
            "pid": pid,
            "timestamp": timestamp,
            "python_version": sys.version,
            "status": "Success",
            "stack_trace": stack_trace
        }

        txt_file = self.output_dir / (
            f"stack_trace_{pid}_{timestamp}.txt"
        )

        json_file = self.output_dir / (
            f"stack_trace_{pid}_{timestamp}.json"
        )

        with open(
            txt_file,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(stack_trace)

        with open(
            json_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4
            )

        return txt_file, json_file


def main():

    parser = argparse.ArgumentParser(
        description="TachyonPulse Stack Trace Collector"
    )

    parser.add_argument(
        "--pid",
        type=int,
        required=True,
        help="Target Python process ID"
    )

    args = parser.parse_args()

    collector = StackTraceCollector()

    print("\nTACHYONPULSE")
    print("==============================")

    print("Stack Trace Collection Started")

    print("Target PID:", args.pid)

    try:

        stack_trace = collector.collect_stack_trace(
            args.pid
        )

        txt_file, json_file = collector.save_stack_trace(
            args.pid,
            stack_trace
        )

        print("\nCollection Successful!")

        print("TXT File:", txt_file)

        print("JSON File:", json_file)

    except subprocess.TimeoutExpired:

        print("\nError: Collection timed out.")

    except (ValueError, RuntimeError) as error:

        print("\nCollection Error:", error)

    except OSError as error:

        print("\nSystem Error:", error)


if __name__ == "__main__":

    main()
