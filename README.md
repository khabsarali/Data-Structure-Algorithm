# Data Structures and Algorithms — Seven Labs

BS Software Engineering, UAJK | Session 2025–2029

| Lab | Topic | Programs |
|---|---|---|
| 1 | [Array Basics](LAB-01_Array_Basics/) | `array_basic.cpp` |
| 2 | [Array Insertion](LAB-02_Array_Insertion/) | `insertion_by_address.cpp`, `insertion_by_value.cpp` |
| 3 | [Array Deletion](LAB-03_Array_Deletion/) | `deletion_by_address.cpp`, `deletion_by_value.cpp` |
| 4 | [Linear Search](LAB-04_Linear_Search/) | `linear_search.cpp` |
| 5 | [Binary Search](LAB-05_Binary_Search/) | `binary_search.cpp` |
| 6 | [Singly Linked List](LAB-06_Singly_Linked_List/) | `singly_linked_list.cpp` |
| 7 | [Doubly Linked List](LAB-07_Doubly_Linked_List/) | `doubly_linked_list.cpp` |

Nine independent C++ programs cover the seven lab topics. Each has its own main function: compile one source file at a time. Each lab folder includes task explanations, examples, compilation instructions and Roman Urdu notes.

Arrays use a capacity of 100 integers and 1-based user positions. Invalid sizes, malformed numeric input, full-array insertions and invalid positions are rejected. Value-based insertion inserts before the first matching target; value-based deletion removes the first match. Address-based operations use a real pointer derived from a validated position, not an arbitrary typed memory address. Binary search requires ascending input and returns the first match. Linked lists release all allocated nodes.

## Automated regression tests

Install Python 3 and a C++17-capable `g++` compiler on PATH. From the repository root:

```bash
python3 tests/run_labs.py
```

On Windows, use `python tests/run_labs.py` if Python is available under that command. The runner compiles each of the nine independent programs with warnings enabled into a temporary directory and checks 34 normal and boundary cases. It verifies exit codes and relevant output without relying on memory addresses. No build artifacts are left in the repository.
