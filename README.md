# Workload size vs execution time

Computing Systems (BSc DS and AI, Semester 1), Mission 3, Option 1.
Harshil, roll number 2026eb1100009.

## Question
Does the time a program takes grow in proportion to the amount of work it is given?

## Prediction (written before running)
I think the loop time will grow roughly in proportion to the input size, so 20x more work should take about 20x longer. I think sorting will grow slightly faster than proportionally, because each item needs more comparisons as the list gets bigger, and it will also use more memory.

## Environment
- Device: MacBook Air 13-inch, Apple M5 (10 cores: 4 performance, 6 efficiency), 16 GB memory
- OS: macOS 27.0.1, arm64
- Python 3.14.7
- Everything ran locally on this laptop. No remote or cloud environment was used.

## Files
- `workload_test.py`: the program
- `results.csv`: output saved by the second run
- `README.md`: this file

## What the program does
- Task A: adds up i*i for i from 0 to n using a plain Python loop (CPU bound).
- Task B: builds a list of n random integers (fixed seed) and sorts it.
- Each size is run 5 times. The program reports the minimum and the average time using `time.perf_counter()`.
- Sizes: Task A uses 1M, 5M and 20M. Task B uses 100k, 500k and 2M.

## How to run
```
python3 workload_test.py
```
It prints a table and writes `results.csv` in the same folder. No extra packages are needed.

## Results (seconds, 5 repeats each, two separate runs)
A
Task A (loop)

| Size | Run 1 min | Run 1 avg | Run 2 min | Run 2 avg |
|---|---|---|---|---|
| 1,000,000 | 0.0177 | 0.0179 | 0.0167 | 0.0177 |
| 5,000,000 | 0.0884 | 0.0887 | 0.0851 | 0.0857 |
| 20,000,000 | 0.3558 | 0.3562 | 0.3430 | 0.3451 |

Task B (build and sort)

| Size | Run 1 min | Run 1 avg | Run 2 min | Run 2 avg |
|---|---|---|---|---|
| 100,000 | 0.0156 | 0.0159 | 0.0158 | 0.0161 |
| 500,000 | 0.0854 | 0.0859 | 0.0872 | 0.0930 |
| 2,000,000 | 0.4043 | 0.4061 | 0.4112 | 0.4191 |

## Scaling (minimum times, compared with the smallest size)

| Task | Size increase | Run 1 time increase | Run 2 time increase |
|---|---|---|---|
| A | 5x | 4.99x | 5.10x |
| A | 20x | 20.1x | 20.5x |
| B | 5x | 5.47x | 5.52x |
| B | 20x | 25.9x | 26.0x |

## Short summary
The loop scaled almost exactly in proportion to the input size. Sorting grew a little faster than the input size, which fits sorting needing more work per item as the list grows. The two runs agreed within a few percent.

## Limitations
- Other apps were open on the laptop, so some background activity could not be controlled.
- Task B timing includes creating the random list as well as sorting it, so it is not a pure sorting measurement.
- Memory use was not measured in this program.
- Python on the M5 may run on either performance or efficiency cores, and macOS does not let me choose which.

## AI use
Claude helped write the program and the README text. I ran the program myself on my own laptop and the numbers above are from my own runs.
