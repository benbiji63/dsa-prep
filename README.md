# DSA Prep

A personal collection of data structures and algorithms problems solved in Python while preparing for technical interviews. Solutions are organized by pattern and written in a LeetCode-style format.

## Structure

```
dsa-prep/
└── leetcode/    # Solutions to LeetCode problems
```

Each file contains a `Solution` class (and supporting node definitions where needed), mirroring LeetCode's expected interface.

## Topics Covered

Solutions in this repo touch on patterns such as:

- Arrays & Hashing
- Sliding Window
- Two Pointers
- Binary Search
- Linked Lists
- Trees (BFS & DFS)
- Matrix / Graph Traversal (BFS)
- And more!

The collection is a work in progress and grows as new problems are solved.


## Running a Solution

There is no shared test harness. Each file can be run or imported directly, then instantiated to call its methods:

```python
from leetcode.valid_anagram import Solution

print(Solution().isAnagram("listen", "silent"))  # True
```

Or run a file directly:

```bash
python leetcode/valid_anagram.py
```

## Notes

- Files are named after the problem and live in `leetcode/`.
- Solutions prioritize clarity and standard patterns over micro-optimizations.
- This repo is for personal practice and reference.
