import subprocess
import sys
import argparse

def main() -> None:

    parser = argparse.ArgumentParser(
        prog="moss",
        description="Maker Of StubS. Execute a python file to automatically generate" \
        "data types from objects returned from annotated functions.",

    )
    
    parser.add_argument("filename")
    args = parser.parse_args()
    filename = args.filename

    with open(filename, "r") as entry:
        
    print("hello world ")


if __name__ == "__main__":
    main()
