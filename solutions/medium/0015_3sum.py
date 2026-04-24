"""
Problem 0015 - 3Sum
Difficulty: Medium
Link: https://leetcode.com/problems/3sum/

------------------------------------------------------------
PROBLEM DESCRIPTION
------------------------------------------------------------
Given an integer array `nums`, return all the triplets
[nums[i], nums[j], nums[k]] such that:
  - i != j, i != k, and j != k
  - nums[i] + nums[j] + nums[k] == 0

The solution set must not contain duplicate triplets.

------------------------------------------------------------
EXAMPLES
------------------------------------------------------------
Example 1:
    Input : nums = [-1, 0, 1, 2, -1, -4]
    Output: [[-1, -1, 2], [-1, 0, 1]]

Example 2:
    Input : nums = [0, 1, 1]
    Output: []

Example 3:
    Input : nums = [0, 0, 0]
    Output: [[0, 0, 0]]

------------------------------------------------------------
APPROACH  — Sort + Two Pointers
------------------------------------------------------------
Key insight: sort the array first.  Fix one element `nums[i]` and
use two pointers (`left`, `right`) to find pairs that sum to
`-nums[i]` in the remaining subarray.  Sorting also makes duplicate
skipping straightforward.

Steps:
1. Sort `nums`.
2. Iterate `i` from 0 to n-3 (inclusive):
   a. Skip duplicates: if `i > 0` and `nums[i] == nums[i-1]`, continue.
   b. Early exit: if `nums[i] > 0`, no triple can sum to zero (sorted).
   c. Set `left = i + 1`, `right = n - 1`.
   d. While `left < right`:
      - Compute `total = nums[i] + nums[left] + nums[right]`.
      - If `total == 0`: record triplet; skip duplicate `left` values;
        skip duplicate `right` values; move both pointers inward.
      - If `total < 0`: increment `left` (need a larger value).
      - If `total > 0`: decrement `right` (need a smaller value).
3. Return the results list.

------------------------------------------------------------
COMPLEXITY
------------------------------------------------------------
Time  : O(n²)  — O(n log n) sort + O(n) two-pointer scan for each of
                  the n elements.
Space : O(n)   — sorting may use O(n) space (Timsort); output excluded.
"""

from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        n = len(nums)

        for i in range(n - 2):
            # Skip duplicate values for the first element
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # All remaining values are positive — impossible to reach 0
            if nums[i] > 0:
                break

            left, right = i + 1, n - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])

                    # Skip duplicates for the second element
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    # Skip duplicates for the third element
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1

                    left += 1
                    right -= 1

                elif total < 0:
                    left += 1   # sum too small → move left pointer right
                else:
                    right -= 1  # sum too large → move right pointer left

        return result


# ---------------------------------------------------------------
# Quick smoke-test — run with: python 0015_3sum.py
# ---------------------------------------------------------------
if __name__ == "__main__":
    sol = Solution()

    assert sorted(sol.threeSum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]
    assert sol.threeSum([0, 1, 1]) == []
    assert sol.threeSum([0, 0, 0]) == [[0, 0, 0]]
    assert sol.threeSum([]) == []           # empty input
    assert sol.threeSum([1, 2, 3]) == []    # no valid triplet

    print("All test cases passed!")
