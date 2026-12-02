# Computing Systems – Mission 3: Does workload affect performance?

BSc 1st Semester – Data Science & AI, Individual Assignment (Option 1).

## Question
How does the execution time of a sorting program change when the workload (number of items to sort) grows?

## Prediction (written before running)
If the list size doubles, the time will also double (about 2×).

## What the program does
`workload_test.py` creates a list of random numbers and sorts it with **bubble sort** at four workload sizes: 1,000, 2,000, 4,000 and 8,000 numbers. Each size is run **3 times** and averaged. A fixed random seed (42) means every run sorts the same numbers, so the test is fair. Each result is checked against Python's `sorted()` to make sure the sort is correct.

## Environment (local, not cloud)
- Device: my own desktop PC
- OS: Windows 11 Pro, version 25H2 (build 26200)
- CPU: AMD Ryzen 5 7600X (6 cores, 12 threads)
- RAM: 16 GB DDR5
- Python: 3.14.7

## How to run it
1. Install Python 3.
2. Download `workload_test.py` into a folder.
3. Open Command Prompt in that folder and run:
   ```
   py workload_test.py
   ```
   (On some systems the command is `python workload_test.py`.)
4. The times are printed on screen and saved to `results.csv`.

## My results

| Size | Average time (s) | Slower than previous size by |
|------|------------------|------------------------------|
| 1000 | 0.025 | – |
| 2000 | 0.102 | 4.08× |
| 4000 | 0.420 | 4.12× |
| 8000 | 1.692 | 4.03× |

Screenshot of the actual run: `output_screenshot.png`

## What it shows
My prediction (2×) was wrong. Each time the size doubled, the time grew about **4×**. Bubble sort makes repeated passes over the list, so doubling the size makes each pass longer *and* adds more passes: 2 × 2 = 4. This is quadratic time, O(n²).

## Limitations
- Tested on one PC only; times will differ on other computers.
- Other background programs were running, which can add small delays.
- Only one sorting algorithm was tested.
