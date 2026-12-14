class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        n=len(code)
        res=[]
        if k==0:
            return [0]*(len(code))
        if k>0:
            l=0
            
            for r in range(len(code)):
                s=0
                for j in range(k):
                    s+=code[(r+j+1)%n]
                res.append(s)
            return res
        if k<0:
            for r in range(len(code)):
                s=0
                for j in range(-k):
                    s+=code[(r-j-1)%n]
                res.append(s)
            return res

        
