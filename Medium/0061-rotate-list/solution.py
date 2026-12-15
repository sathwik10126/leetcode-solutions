# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        if head==None:
            return head
        n=0
        temp=head
        while temp:
            n+=1
            temp=temp.next
        k=k%n
        if k==0:
            return head
        i=0
        temp=head
        prev=None
        while i<n-k and temp!=None:
            prev=temp
            temp=temp.next
            i+=1
        l1=prev
        l2=temp
        last=temp
        while last.next:
            last=last.next
        last.next=head
        l1.next=None

        return l2
