# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        
        if head==None:
            return head
        if head.next==None:
            return head
        dummy=ListNode(None)
        dummy.next=head
        prev=dummy
        
        
        while prev.next  and prev.next.next:
            first=prev.next
            second=prev.next.next

            nxt=second.next
            second.next=first
            first.next=nxt
            
            
            prev.next=second
            prev=first
        

        
            
            
        return dummy.next
