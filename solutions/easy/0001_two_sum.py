"""
Problem 0001 - Two Sum
Difficulty: Easy
Link: https://leetcode.com/problems/two-sum/

------------------------------------------------------------
PROBLEM DESCRIPTION
------------------------------------------------------------
Given an array of integers `nums` and an integer `target`, return the
indices of the two numbers that add up to `target`.

You may assume that each input would have exactly one solution, and you
may not use the same element twice.

You can return the answer in any order.

------------------------------------------------------------
EXAMPLES
------------------------------------------------------------
Example 1:
    Input : nums = [2, 7, 11, 15], target = 9
    Output: [0, 1]
    Reason : nums[0] + nums[1] = 2 + 7 = 9

Example 2:
    Input : nums = [3, 2, 4], target = 6
    Output: [1, 2]

Example 3:
    Input : nums = [3, 3], target = 6
    Output: [0, 1]

------------------------------------------------------------
APPROACH  — Hash Map (One Pass)
------------------------------------------------------------
Key insight: for every number `x` in the array, we need to find
`target - x`.  Instead of scanning the whole array again (O(n²)),
we store each number we have seen so far in a hash map that maps
value → index.

Steps:
1. Create an empty hash map `seen`.
2. Iterate over the array with index `i` and value `num`.
3. Compute `complement = target - num`.
4. If `complement` is already in `seen`, we found our pair → return
   [seen[complement], i].
5. Otherwise, store `num: i` in `seen` and continue.

------------------------------------------------------------
COMPLEXITY
------------------------------------------------------------
Time  : O(n)  — single pass through the array.
Space : O(n)  — hash map stores at most n entries.
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}  # value -> index

        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i

        return []  # guaranteed to find a solution per problem constraints


# ---------------------------------------------------------------
# Quick smoke-test — run with: python 0001_two_sum.py
# ---------------------------------------------------------------
if __name__ == "__main__":
    sol = Solution()

    assert sol.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert sol.twoSum([3, 2, 4], 6) == [1, 2]
    assert sol.twoSum([3, 3], 6) == [0, 1]

    print("All test cases passed!")
