class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # sort, count
        # [1,1,1,2,2,3]
        res = -1
        last_num = 0
        cur = 0
        highest = 0

        nums.sort()
        for i in range(len(nums)):
            if nums[i] != last_num:
                cur = 1
                last_num = nums[i]
            cur +=1
            if cur > highest:
                highest = cur
                res =  nums[i]
        
        return res
                
            

        