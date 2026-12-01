class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        l=len(nums)//2
        x=[]
        y=[]
        for i in range(0,l):
            x.append(nums[i])
        for i in range(l,len(nums)):
            y.append(nums[i])
        res=[]
        for i in range(n):
            res.append(x[i])
            res.append(y[i])
        return res
        
        