class Solution(object):
    def reversePrefix(self, word, ch):
        """
        :type word: str
        :type ch: str
        :rtype: str
        """
        res=""
        l=[]
        st=[]
        j=0
        if ch not in word :
            return word
        for i in word:
            st.append(i)
            j+=1
            if st[-1]==ch:
                break
               
        while st:
            res+=st.pop()

        return res+word[j:len(word)]

            
        
