# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        s=[]
        temp=head
        while temp:
            s.append(temp.val)
            temp=temp.next
        l=0
        r=len(s)-1
        ms=0
        while l<r:
            su=s[l]+s[r]
            ms=max(ms,su)
            l+=1
            r-=1
        return ms

