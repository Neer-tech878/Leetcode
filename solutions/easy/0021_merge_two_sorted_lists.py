"""
Problem 0021 - Merge Two Sorted Lists
Difficulty: Easy
Link: https://leetcode.com/problems/merge-two-sorted-lists/

------------------------------------------------------------
PROBLEM DESCRIPTION
------------------------------------------------------------
You are given the heads of two sorted linked lists `list1` and `list2`.
Merge the two lists into one sorted list. The list should be made by
splicing together the nodes of the first two lists.

Return the head of the merged linked list.

------------------------------------------------------------
EXAMPLES
------------------------------------------------------------
Example 1:
    Input : list1 = [1, 2, 4], list2 = [1, 3, 4]
    Output: [1, 1, 2, 3, 4, 4]

Example 2:
    Input : list1 = [], list2 = []
    Output: []

Example 3:
    Input : list1 = [], list2 = [0]
    Output: [0]

------------------------------------------------------------
APPROACH  — Iterative with a Dummy Node
------------------------------------------------------------
Key insight: use a dummy (sentinel) node as the head of the result
list.  Keep a `current` pointer that always points to the last node
added.  At each step pick the smaller head from the two lists, attach
it to `current`, and advance that list's pointer.

Steps:
1. Create a dummy node; set `current = dummy`.
2. While both lists are non-empty:
   - Compare `list1.val` and `list2.val`.
   - Attach the smaller node to `current.next`.
   - Advance the corresponding list pointer and `current`.
3. Attach the remaining non-empty list directly (already sorted).
4. Return `dummy.next` (the true head of the merged list).

------------------------------------------------------------
COMPLEXITY
------------------------------------------------------------
Time  : O(m + n)  — visit each node exactly once.
Space : O(1)      — only a constant number of extra pointers used.
"""

from typing import Optional


class ListNode:
    """Singly-linked list node."""
    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(
        self,
        list1: Optional[ListNode],
        list2: Optional[ListNode],
    ) -> Optional[ListNode]:
        dummy = ListNode()      # sentinel — its .next will be our answer
        current = dummy

        while list1 and list2:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next
            current = current.next

        # Attach whatever is left (at most one list is non-empty here)
        current.next = list1 if list1 else list2

        return dummy.next


# ---------------------------------------------------------------
# Helper utilities for testing
# ---------------------------------------------------------------
def make_list(values: list) -> Optional[ListNode]:
    """Build a linked list from a Python list and return its head."""
    dummy = ListNode()
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def list_to_python(head: Optional[ListNode]) -> list:
    """Convert a linked list back to a Python list."""
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


# ---------------------------------------------------------------
# Quick smoke-test — run with: python 0021_merge_two_sorted_lists.py
# ---------------------------------------------------------------
if __name__ == "__main__":
    sol = Solution()

    merged = sol.mergeTwoLists(make_list([1, 2, 4]), make_list([1, 3, 4]))
    assert list_to_python(merged) == [1, 1, 2, 3, 4, 4]

    merged = sol.mergeTwoLists(None, None)
    assert list_to_python(merged) == []

    merged = sol.mergeTwoLists(None, make_list([0]))
    assert list_to_python(merged) == [0]

    print("All test cases passed!")
