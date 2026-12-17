# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        asl = []
        cp = head
        while cp != None:
            asl.append(cp.val)
            cp = cp.next
        asl.pop(len(asl) - n)

        if not asl:
            return
        heddy = None
        curr = None
        for i in range(len(asl)):
            if i == 0:
                heddy = ListNode(asl[i])
                curr = heddy
            else:
                curr.next = ListNode(asl[i])
                curr = curr.next
        return heddy