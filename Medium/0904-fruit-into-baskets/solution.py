class Solution(object):
    def totalFruit(self, fruits):
        """
        :type fruits: List[int]
        :rtype: int
        """
        l=0
        basket={}
        ml=0
        for i in range(len(fruits)):
            fruit =fruits[i]
            basket[fruit]=basket.get(fruit,0)+1
            while len(basket)>2:
                basket[fruits[l]]-=1
                if basket[fruits[l]]==0:
                    del basket[fruits[l]]
                l+=1
            
            length=i-l+1
            ml=max(ml,length)
        return ml
            
                 

