class Solution(object):
    def makeGood(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]
        for i in s:
            if stack and stack[-1].lower()==i.lower() and stack[-1] != i:
                stack.pop()
            else:
                stack.append(i)
        return "".join(stack)
