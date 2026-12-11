class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        a=[0]*n
        res=[0]*n
        for start,end,update in bookings:
            a[start-1]+=update
            if end<n:
                a[end]-=update
        res[0] = a[0]
        for i in range(1, n):
            res[i] = res[i-1] + a[i]

        return res
        

        

        
