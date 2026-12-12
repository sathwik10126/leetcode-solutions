class Solution(object):
    def strongPasswordCheckerII(self, password):
        """
        :type password: str
        :rtype: bool
        """
        if len(password)<8:
            return False
        sp="!@#$%^&*()-+"
        c=0
        l=False
        u=False
        spc=False
        d=False
        ad=True
        for i in range(len(password)):
            if i>0 and password[i]==password[i-1]:
                return False
            if password[i].isupper():
                u=True
            if password[i].islower():
                l=True
            if password[i].isdigit():
                d=True
            
            if password[i] in sp:
                spc=True
    
        return l and u and d and spc
                
        
            
            
                

            
            
            
        

        

        
