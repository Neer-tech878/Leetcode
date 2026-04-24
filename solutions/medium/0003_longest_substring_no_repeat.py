"""
Problem 0003 - Longest Substring Without Repeating Characters
Difficulty: Medium
Link: https://leetcode.com/problems/longest-substring-without-repeating-characters/

------------------------------------------------------------
PROBLEM DESCRIPTION
------------------------------------------------------------
Given a string `s`, find the length of the longest substring without
duplicate characters.

------------------------------------------------------------
EXAMPLES
------------------------------------------------------------
Example 1:
    Input : s = "abcabcbb"
    Output: 3
    Reason : "abc" is the longest substring without repeating characters.

Example 2:
    Input : s = "bbbbb"
    Output: 1
    Reason : "b" is the longest substring without repeating characters.

Example 3:
    Input : s = "pwwkew"
    Output: 3
    Reason : "wke" is the longest valid substring.

------------------------------------------------------------
APPROACH  — Sliding Window with a Hash Map
------------------------------------------------------------
Key insight: maintain a window [left, right] that always contains
distinct characters.  Use a hash map to record the last seen index
of each character.  When we encounter a duplicate, we shrink the
window from the left by jumping `left` past the previous occurrence.

Steps:
1. Create an empty map `last_seen` (char → last seen index).
2. Set `left = 0`, `max_len = 0`.
3. For each index `right`, character `ch`:
   a. If `ch` is in `last_seen` AND `last_seen[ch] >= left`,
      move `left` to `last_seen[ch] + 1`
      (skip past the earlier duplicate).
   b. Update `last_seen[ch] = right`.
   c. Update `max_len = max(max_len, right - left + 1)`.
4. Return `max_len`.

Note: the condition `last_seen[ch] >= left` is critical — it
prevents us from moving `left` backwards when the old occurrence
is already outside the current window.

------------------------------------------------------------
COMPLEXITY
------------------------------------------------------------
Time  : O(n)  — each character is processed at most twice (enter and
                 possibly trigger a left shift).
Space : O(min(m, n))  — at most min(alphabet size, n) entries in the map.
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen: dict[str, int] = {}
        left = 0
        max_len = 0

        for right, ch in enumerate(s):
            # If duplicate is inside the current window, shrink from left
            if ch in last_seen and last_seen[ch] >= left:
                left = last_seen[ch] + 1

            last_seen[ch] = right
            max_len = max(max_len, right - left + 1)

        return max_len


# ---------------------------------------------------------------
# Quick smoke-test — run with: python 0003_longest_substring_no_repeat.py
# ---------------------------------------------------------------
if __name__ == "__main__":
    sol = Solution()

    assert sol.lengthOfLongestSubstring("abcabcbb") == 3
    assert sol.lengthOfLongestSubstring("bbbbb") == 1
    assert sol.lengthOfLongestSubstring("pwwkew") == 3
    assert sol.lengthOfLongestSubstring("") == 0      # empty string
    assert sol.lengthOfLongestSubstring("au") == 2    # all distinct
    assert sol.lengthOfLongestSubstring("dvdf") == 3  # "vdf"

    print("All test cases passed!")
