"""Compile each independent lab and check representative CLI behavior.

Run with Python 3 and g++ on PATH: python tests/run_labs.py
No dependencies beyond the standard library.
"""
from pathlib import Path
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
FULL = "100 " + " ".join(["0"] * 100) + " 1 9\n"
# source stem, stdin, expected exit status, output fragments
CASES = [
    ("array_basic", "3 4 -2 7\n", 0, ["Original array: 4 -2 7"]),
    ("array_basic", "0\n", 0, ["Original array: "]),
    ("array_basic", "101\n", 1, ["Invalid size."]),
    ("array_basic", "2 7 bad\n", 1, ["Invalid integer."]),
    ("insertion_by_address", "3 1 2 3 2 9\n", 0, ["Updated array: 1 9 2 3"]),
    ("insertion_by_address", "0 1 9\n", 0, ["Updated array: 9"]),
    ("insertion_by_address", "2 1 2 3 9\n", 0, ["Updated array: 1 2 9"]),
    ("insertion_by_address", "2 1 2 0 9\n", 1, ["Invalid position."]),
    ("insertion_by_address", FULL, 1, ["Array is full."]),
    ("insertion_by_value", "3 2 2 3 2 9\n", 0, ["Updated array: 9 2 2 3"]),
    ("insertion_by_value", "2 1 2 8 9\n", 0, ["Value not found."]),
    ("insertion_by_value", FULL, 1, ["Array is full."]),
    ("deletion_by_address", "3 1 2 3 2\n", 0, ["Updated array: 1 3"]),
    ("deletion_by_address", "1 7 1\n", 0, ["Updated array: \n"]),
    ("deletion_by_address", "0\n", 1, ["Array is empty."]),
    ("deletion_by_address", "2 1 2 3\n", 1, ["Invalid position."]),
    ("deletion_by_value", "3 2 2 3 2\n", 0, ["Updated array: 2 3"]),
    ("deletion_by_value", "2 1 2 8\n", 0, ["Value not found."]),
    ("linear_search", "4 3 9 3 7 3\n", 0, ["Found at position 1", "Found at position 3"]),
    ("linear_search", "0 9\n", 0, ["Value not found."]),
    ("binary_search", "5 1 2 2 2 3 2\n", 0, ["Found at position 2\n"]),
    ("binary_search", "3 1 2 3 1\n", 0, ["Found at position 1\n"]),
    ("binary_search", "3 1 2 3 3\n", 0, ["Found at position 3\n"]),
    ("binary_search", "3 1 2 3 4\n", 0, ["Value not found."]),
    ("binary_search", "3 3 1 2\n", 1, ["Array must be sorted"]),
    ("binary_search", "0 9\n", 0, ["Value not found."]),
    ("singly_linked_list", "3 4 5 -1\n", 0, ["Forward: 4 5 -1"]),
    ("singly_linked_list", "0\n", 0, ["Forward: \n"]),
    ("singly_linked_list", "2 7 bad\n", 1, ["Invalid integer."]),
    ("doubly_linked_list", "3 4 5 -1\n", 0, ["Forward: 4 5 -1", "Backward: -1 5 4"]),
    ("doubly_linked_list", "1 7\n", 0, ["Forward: 7", "Backward: 7"]),
    ("doubly_linked_list", "0\n", 0, ["Forward: \n", "Backward: \n"]),
    ("doubly_linked_list", "-1\n", 1, ["Invalid count."]),
    ("doubly_linked_list", "2 7 bad\n", 1, ["Invalid integer."]),
]

def main():
    sources = {p.stem: p for p in ROOT.glob("LAB-*/*.cpp")}
    with tempfile.TemporaryDirectory() as tmp:
        binaries = {}
        for stem in sorted({case[0] for case in CASES}):
            binary = Path(tmp) / (stem + (".exe" if os.name == "nt" else ""))
            subprocess.run(
                ["g++", "-std=c++17", "-Wall", "-Wextra", "-pedantic",
                 str(sources[stem]), "-o", str(binary)],
                check=True, timeout=60,
            )
            binaries[stem] = binary
        for index, (stem, data, status, fragments) in enumerate(CASES, 1):
            result = subprocess.run([str(binaries[stem])], input=data,
                                    text=True, capture_output=True, timeout=5)
            output = result.stdout + result.stderr
            if result.returncode != status or any(f not in output for f in fragments):
                raise AssertionError(f"Case {index}: {stem}, expected exit {status} and {fragments!r}; got exit {result.returncode}, {output!r}")
    print(f"Passed {len(CASES)} cases across {len(binaries)} programs.")

if __name__ == "__main__":
    main()
