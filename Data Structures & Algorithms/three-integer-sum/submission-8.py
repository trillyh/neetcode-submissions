class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = [] 
        nums.sort()
        for p in range(0, len(nums)):
            if nums[p] > 0:
                break
            l, r = p+1, len(nums) - 1
            if (p > 0 and nums[p] == nums[p-1]): 
                continue 

            while l < r:
                total = nums[p] + nums[l] + nums[r]
                if total > 0:
                    r-=1                

                elif total < 0:
                    l+=1
                
                else:
                    res.append([nums[p],nums[l],nums[r]])
                    r-=1
                    l+=1
                    while (l < len(nums) and nums[l] == nums[l-1]):
                        l+=1
        return res
                

                

                




        