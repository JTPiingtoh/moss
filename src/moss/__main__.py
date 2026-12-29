import subprocess
import sys
import argparse
from moss.preprocessors import monitor_preprocessor

def main() -> None:

    parser = argparse.ArgumentParser(
        prog="moss",
        description="Maker Of StubS. Execute a python file to automatically generate" \
        "data types from objects returned from annotated functions.",
    )
    
    parser.add_argument("filename")
    args = parser.parse_args()
    filename = args.filename

    processed_code = ""

    with open(filename, "r") as entry:
        
        source_code = entry.read()
        processed_code = monitor_preprocessor(source_code)

    p = subprocess.run(sys.executable, text=True, capture_output=True, input=processed_code)

    print(p.stdout)
    print(p.stderr)


if __name__ == "__main__":
    main()
