"""T17 benchmark: 1, 2 and 4 workers, three runs per setting.

Protocol from the brief:
Preload 12 W(250) jobs under FCFS. Start timing when you release dispatch and stop
at the last completion. Keep the machine and queue capacity fixed. Use a monotonic
clock.

For each run, report elapsed seconds, throughput (12 / elapsed seconds) and mean
queue wait in milliseconds (start time minus dispatch release, averaged over 12
jobs). Report the median of each metric across the three runs per setting.

Sanity check: with two workers, six ideal waves of 250 ms take 1.5 seconds, or
8 jobs/s. Use your measured values. This workload demonstrates overlapping waits
and cannot establish CPU speedup.

Output: nine raw runs and one summary row per setting, in bench/results/.
"""


def main() -> None:
    raise NotImplementedError


if __name__ == "__main__":
    main()
