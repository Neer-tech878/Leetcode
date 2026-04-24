"""
Problem 0042 - Trapping Rain Water
Difficulty: Hard
Link: https://leetcode.com/problems/trapping-rain-water/

------------------------------------------------------------
PROBLEM DESCRIPTION
------------------------------------------------------------
Given `n` non-negative integers representing an elevation map where
the width of each bar is 1, compute how much water it can trap after
raining.

------------------------------------------------------------
EXAMPLES
------------------------------------------------------------
Example 1:
    Input : height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    Output: 6

    Visualization (each '~' is one unit of trapped water):
        3|          #
        2|    #~~~~~##~#
        1|  #~##~####
        0|____________

Example 2:
    Input : height = [4, 2, 0, 3, 2, 5]
    Output: 9

------------------------------------------------------------
APPROACH  — Two Pointers (O(1) Space)
------------------------------------------------------------
Key insight: the water trapped at position `i` equals
    min(max_left[i], max_right[i]) - height[i]
where `max_left[i]` is the tallest bar to the left (including i)
and `max_right[i]` is the tallest bar to the right (including i).

A naive approach pre-computes both arrays in O(n) space.  The
two-pointer technique eliminates the arrays altogether.

Why two pointers work: the water level at any position is bounded
by the *shorter* of the two sides.  If `max_left <= max_right`, the
left side is the bottleneck — we already know enough to compute the
water at `left` without inspecting the rest of the right side.
Similarly when `max_right < max_left`.

Steps:
1. Set `left = 0`, `right = n - 1`, `max_left = 0`, `max_right = 0`, `water = 0`.
2. While `left < right`:
   - If `height[left] <= height[right]`:
       * Update `max_left = max(max_left, height[left])`.
       * Add `max_left - height[left]` to `water`.
       * Increment `left`.
   - Else:
       * Update `max_right = max(max_right, height[right])`.
       * Add `max_right - height[right]` to `water`.
       * Decrement `right`.
3. Return `water`.

------------------------------------------------------------
COMPLEXITY
------------------------------------------------------------
Time  : O(n)  — single pass with two pointers.
Space : O(1)  — only four scalar variables besides the input.
"""

from typing import List


class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        max_left, max_right = 0, 0
        water = 0

        while left < right:
            if height[left] <= height[right]:
                # Left side is the bottleneck
                max_left = max(max_left, height[left])
                water += max_left - height[left]
                left += 1
            else:
                # Right side is the bottleneck
                max_right = max(max_right, height[right])
                water += max_right - height[right]
                right -= 1

        return water


# ---------------------------------------------------------------
# Quick smoke-test — run with: python 0042_trapping_rain_water.py
# ---------------------------------------------------------------
if __name__ == "__main__":
    sol = Solution()

    assert sol.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert sol.trap([4, 2, 0, 3, 2, 5]) == 9
    assert sol.trap([]) == 0           # edge: empty array
    assert sol.trap([3, 0, 3]) == 3    # simple valley
    assert sol.trap([1, 2, 3]) == 0    # ascending — no water trapped
    assert sol.trap([3, 2, 1]) == 0    # descending — no water trapped

    print("All test cases passed!")
