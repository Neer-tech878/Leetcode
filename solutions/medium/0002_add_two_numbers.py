"""
Problem 0002 - Add Two Numbers
Difficulty: Medium
Link: https://leetcode.com/problems/add-two-numbers/

------------------------------------------------------------
PROBLEM DESCRIPTION
------------------------------------------------------------
You are given two non-empty linked lists representing two non-negative
integers. The digits are stored in reverse order, and each of their
nodes contains a single digit.  Add the two numbers and return the
sum as a linked list (also in reverse order).

You may assume the two numbers do not have leading zeros, except the
number 0 itself.

------------------------------------------------------------
EXAMPLES
------------------------------------------------------------
Example 1:
    Input : l1 = [2, 4, 3], l2 = [5, 6, 4]
    Output: [7, 0, 8]
    Reason : 342 + 465 = 807  (digits stored in reverse order)

Example 2:
    Input : l1 = [0], l2 = [0]
    Output: [0]

Example 3:
    Input : l1 = [9, 9, 9, 9, 9, 9, 9], l2 = [9, 9, 9, 9]
    Output: [8, 9, 9, 9, 0, 0, 0, 1]

------------------------------------------------------------
APPROACH  — Digit-by-Digit Addition with Carry
------------------------------------------------------------
Key insight: this mirrors how we add numbers by hand — work from the
least-significant digit (list head) to the most significant.  Track
the carry between positions.

Steps:
1. Create a dummy head node; keep a `current` pointer on it.
2. Initialise `carry = 0`.
3. While either list is non-empty OR there is a carry:
   a. Extract the current digits (0 if a list is exhausted).
   b. Compute `total = digit1 + digit2 + carry`.
   c. `carry = total // 10`; new node digit = `total % 10`.
   d. Append the new node and advance `current`.
   e. Advance both list pointers (if non-None).
4. Return `dummy.next`.

------------------------------------------------------------
COMPLEXITY
------------------------------------------------------------
Time  : O(max(m, n))  — iterate over the longer list once.
Space : O(max(m, n))  — the result list has at most max(m, n) + 1 nodes.
"""

from typing import Optional


class ListNode:
    """Singly-linked list node."""
    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(
        self,
        l1: Optional[ListNode],
        l2: Optional[ListNode],
    ) -> Optional[ListNode]:
        dummy = ListNode()
        current = dummy
        carry = 0

        while l1 or l2 or carry:
            digit1 = l1.val if l1 else 0
            digit2 = l2.val if l2 else 0

            total = digit1 + digit2 + carry
            carry = total // 10
            current.next = ListNode(total % 10)
            current = current.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next


# ---------------------------------------------------------------
# Helper utilities for testing
# ---------------------------------------------------------------
def make_list(values: list) -> Optional[ListNode]:
    dummy = ListNode()
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def list_to_python(head: Optional[ListNode]) -> list:
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


# ---------------------------------------------------------------
# Quick smoke-test — run with: python 0002_add_two_numbers.py
# ---------------------------------------------------------------
if __name__ == "__main__":
    sol = Solution()

    result = sol.addTwoNumbers(make_list([2, 4, 3]), make_list([5, 6, 4]))
    assert list_to_python(result) == [7, 0, 8]

    result = sol.addTwoNumbers(make_list([0]), make_list([0]))
    assert list_to_python(result) == [0]

    result = sol.addTwoNumbers(
        make_list([9, 9, 9, 9, 9, 9, 9]),
        make_list([9, 9, 9, 9]),
    )
    assert list_to_python(result) == [8, 9, 9, 9, 0, 0, 0, 1]

    print("All test cases passed!")
