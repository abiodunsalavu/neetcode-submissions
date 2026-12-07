class Solution:
    def search(self, nums: List[int], target: int) -> int:
       # creating two pointers, one left and one right
        left = 0 
        right = len(nums) - 1
       # using checks to make sure left and right move accordingly
       # if the midpoint is smaller than the target move the right pointer, move the left if bigger than target 
        while left <= right:
            midpoint = (right + left) // 2
            if nums[midpoint] == target:
                return midpoint
            else:
                if nums[midpoint] < target:
                    left = midpoint + 1 
                if nums[midpoint] > target: 
                    right = midpoint - 1 
        return -1
        