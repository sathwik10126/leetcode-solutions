# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        if head.next==None:
            return head
        prev=None
        i=0
        temp=head
        while i<left-1:
            prev=temp
            temp=temp.next
            i+=1
                                                                                
        temp1=temp
        prevv=None
        i=0
        while i<(right-left+1):
            nex=temp1.next
            temp1.next=prevv
            prevv=temp1
            temp1=nex
            i+=1
            
        if prev!= None:
            prev.next = prevv
        else:
            head = prevv
        temp.next = temp1

        return head
