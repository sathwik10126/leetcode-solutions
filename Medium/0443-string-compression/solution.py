class Solution:
    def compress(self, chars: list[str]) -> int:
        res=""
        l=0
        r=0
        while r<len(chars):
            c=0
            while r<len(chars) and chars[l]==chars[r]:
                c+=1
                r+=1
            
    
    
            res+=chars[l]
            l=r
            if c>1:
                res+=str(c)
    
        chars[:]=list(res)

        return len(chars)
