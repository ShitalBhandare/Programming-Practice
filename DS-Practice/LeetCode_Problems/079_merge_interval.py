'''
Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals, and return an array of the non-overlapping intervals that cover all the intervals in the input.

 

Example 1:

Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
Explanation: Since intervals [1,3] and [2,6] overlap, merge them into [1,6].


'''

def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
  if not intervals:
    return []

  # 1. Sort intervals by start time
  intervals.sort(key=lambda x: x[0])

  merged = [intervals[0]]

  # 2. Iterate and merge overlapping intervals
  for current in intervals[1:]:
    last_merged = merged[-1]

    # Check if current interval overlaps with the last merged interval
    if current[0] <= last_merged[1]:
      last_merged[1] = max(last_merged[1], current[1])
    else:
      merged.append(current)

  return merged


# Example usage:
data = [[1, 3], [2, 6], [8, 10], [15, 18]]
print(merge_intervals(data))  # Output: [[1, 6], [8, 10], [15, 18]]
