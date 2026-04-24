"""
Problem 0704 - Binary Search
Difficulty: Easy
Link: https://leetcode.com/problems/binary-search/

------------------------------------------------------------
PROBLEM DESCRIPTION
------------------------------------------------------------
Given an array of integers `nums` which is sorted in ascending order,
and an integer `target`, write a function to search `target` in `nums`.
If `target` exists, return its index; otherwise, return -1.

You must write an algorithm with O(log n) runtime complexity.

------------------------------------------------------------
EXAMPLES
------------------------------------------------------------
Example 1:
    Input : nums = [-1, 0, 3, 5, 9, 12], target = 9
    Output: 4
    Reason : 9 exists in nums at index 4.

Example 2:
    Input : nums = [-1, 0, 3, 5, 9, 12], target = 2
    Output: -1
    Reason : 2 does not exist in nums.

------------------------------------------------------------
APPROACH  — Classic Binary Search
------------------------------------------------------------
Key insight: because the array is sorted, we can repeatedly halve the
search space by comparing the middle element with `target`.

Steps:
1. Set two pointers: `left = 0`, `right = len(nums) - 1`.
2. While `left <= right`:
   a. Compute `mid = left + (right - left) // 2`
      (avoids integer overflow compared to `(left + right) // 2`).
   b. If `nums[mid] == target` → found, return `mid`.
   c. If `nums[mid] < target`  → target is in the right half; set `left  = mid + 1`.
   d. If `nums[mid] > target`  → target is in the left half; set `right = mid - 1`.
3. If the loop ends without finding the target, return -1.

------------------------------------------------------------
COMPLEXITY
------------------------------------------------------------
Time  : O(log n) — each iteration halves the search space.
Space : O(1)     — only three integer pointers used.
"""

from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2  # safe mid to avoid overflow

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1   # target is in the right half
            else:
                right = mid - 1  # target is in the left half

        return -1  # target not found


# ---------------------------------------------------------------
# Quick smoke-test — run with: python 0704_binary_search.py
# ---------------------------------------------------------------
if __name__ == "__main__":
    sol = Solution()

    assert sol.search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert sol.search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert sol.search([5], 5) == 0              # single element, found
    assert sol.search([5], 3) == -1             # single element, not found
    assert sol.search([-1, 0, 3, 5, 9, 12], -1) == 0   # first element
    assert sol.search([-1, 0, 3, 5, 9, 12], 12) == 5   # last element

    print("All test cases passed!")
