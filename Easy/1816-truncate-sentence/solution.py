class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        r=s.split()
        r=r[:k]
        return " ".join(r)
        
