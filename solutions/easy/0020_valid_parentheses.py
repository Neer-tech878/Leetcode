"""
Problem 0020 - Valid Parentheses
Difficulty: Easy
Link: https://leetcode.com/problems/valid-parentheses/

------------------------------------------------------------
PROBLEM DESCRIPTION
------------------------------------------------------------
Given a string `s` containing just the characters '(', ')', '{', '}',
'[', and ']', determine if the input string is valid.

An input string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.

------------------------------------------------------------
EXAMPLES
------------------------------------------------------------
Example 1:
    Input : s = "()"
    Output: True

Example 2:
    Input : s = "()[]{}"
    Output: True

Example 3:
    Input : s = "(]"
    Output: False

Example 4:
    Input : s = "([)]"
    Output: False

Example 5:
    Input : s = "{[]}"
    Output: True

------------------------------------------------------------
APPROACH  — Stack
------------------------------------------------------------
Key insight: when we encounter an opening bracket we don't know yet
whether it will be closed correctly — so we *defer* the check by
pushing it onto a stack.  When we encounter a closing bracket, we
check whether the top of the stack holds its matching open bracket.

Steps:
1. Create an empty stack and a mapping from closing → opening bracket.
2. Iterate over each character `ch` in `s`.
   a. If `ch` is an opening bracket → push onto the stack.
   b. If `ch` is a closing bracket:
      - If the stack is empty, there is no matching open bracket → False.
      - Pop the top and check whether it matches `ch` via the map.
        If it doesn't match → False.
3. After the loop the string is valid only if the stack is empty
   (every open bracket was properly closed).

------------------------------------------------------------
COMPLEXITY
------------------------------------------------------------
Time  : O(n)  — single scan through the string.
Space : O(n)  — stack can hold at most n/2 open brackets.
"""


class Solution:
    def isValid(self, s: str) -> bool:
        # Maps each closing bracket to its expected opening bracket
        matching = {')': '(', '}': '{', ']': '['}
        stack = []

        for ch in s:
            if ch in '({[':
                stack.append(ch)
            else:
                # Closing bracket — stack must be non-empty and top must match
                if not stack or stack[-1] != matching[ch]:
                    return False
                stack.pop()

        # Valid only when all open brackets have been closed
        return len(stack) == 0


# ---------------------------------------------------------------
# Quick smoke-test — run with: python 0020_valid_parentheses.py
# ---------------------------------------------------------------
if __name__ == "__main__":
    sol = Solution()

    assert sol.isValid("()") is True
    assert sol.isValid("()[]{}") is True
    assert sol.isValid("(]") is False
    assert sol.isValid("([)]") is False
    assert sol.isValid("{[]}") is True
    assert sol.isValid("") is True       # empty string is valid
    assert sol.isValid("(") is False     # unclosed bracket

    print("All test cases passed!")
