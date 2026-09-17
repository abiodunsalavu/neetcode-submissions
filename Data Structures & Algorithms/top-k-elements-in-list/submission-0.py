class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        for num in nums:
            if num in seen: 
                seen[num] = seen[num]+ 1
            else:
                seen[num] = 1
        result = sorted(seen, key=lambda num: seen[num], reverse = True)
        return result[:k]

     

        