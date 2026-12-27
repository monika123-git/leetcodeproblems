class Solution:
    
    def findDuplicates(self, nums: list[int]) -> list[int]:
        res = []
        
        for x in nums:
            val = abs(x)
            i = val - 1
            
            if nums[i] < 0:
                res.append(val)
            else:
                nums[i] = -nums[i]
                
        return res

        