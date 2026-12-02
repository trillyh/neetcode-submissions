class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        return self.merge_sort(nums)


    def merge_sort(self, arr):
        if len(arr) == 1:
            return arr

        mid = len(arr)//2
        left = self.merge_sort(arr[:mid]) 
        right = self.merge_sort(arr[mid:])

        return self.merge(left, right)
    
    """
    this function perform sorting and merging
    two subarrays
    """
    def merge(self, left, right):
        l, r = 0, 0

        res = []
        while l < len(left) and r < len(right):
            if left[l] <= right[r]:
                res.append(left[l])
                l+=1
            else:
                res.append(right[r])
                r+=1

        res.extend(left[l:])
        res.extend(right[r:])
        return res
        
                
