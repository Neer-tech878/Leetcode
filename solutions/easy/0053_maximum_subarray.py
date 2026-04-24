"""
Problem 0053 - Maximum Subarray
Difficulty: Easy
Link: https://leetcode.com/problems/maximum-subarray/

------------------------------------------------------------
PROBLEM DESCRIPTION
------------------------------------------------------------
Given an integer array `nums`, find the subarray with the largest sum
and return that sum.

A subarray is a contiguous part of an array.

------------------------------------------------------------
EXAMPLES
------------------------------------------------------------
Example 1:
    Input : nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    Output: 6
    Reason : Subarray [4, -1, 2, 1] has the largest sum = 6.

Example 2:
    Input : nums = [1]
    Output: 1

Example 3:
    Input : nums = [5, 4, -1, 7, 8]
    Output: 23

------------------------------------------------------------
APPROACH  — Kadane's Algorithm
------------------------------------------------------------
Key insight: at each position we decide whether to *extend* the
current running subarray or *start fresh* from the current element.
Extending is worthwhile only when the running sum stays positive;
otherwise we'd be dragging down any future element we add.

Steps:
1. Initialise `current_sum = nums[0]` and `max_sum = nums[0]`.
2. For each element `num` starting from index 1:
   a. `current_sum = max(num, current_sum + num)`
      — either extend the existing subarray or restart at `num`.
   b. `max_sum = max(max_sum, current_sum)`
      — track the global maximum.
3. Return `max_sum`.

Why it works: if `current_sum` would become negative after adding
`num`, it can only *hurt* future elements — so we reset to just `num`.

------------------------------------------------------------
COMPLEXITY
------------------------------------------------------------
Time  : O(n)  — single pass.
Space : O(1)  — only two scalar variables needed.
"""

from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_sum = nums[0]
        max_sum = nums[0]

        for num in nums[1:]:
            # Either extend current subarray or start a new one here
            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)

        return max_sum


# ---------------------------------------------------------------
# Quick smoke-test — run with: python 0053_maximum_subarray.py
# ---------------------------------------------------------------
if __name__ == "__main__":
    sol = Solution()

    assert sol.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert sol.maxSubArray([1]) == 1
    assert sol.maxSubArray([5, 4, -1, 7, 8]) == 23
    assert sol.maxSubArray([-1]) == -1         # all-negative array
    assert sol.maxSubArray([-2, -1]) == -1     # choose the least negative

    print("All test cases passed!")
