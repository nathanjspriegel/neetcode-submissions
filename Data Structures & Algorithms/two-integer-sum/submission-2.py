class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i, n in enumerate(nums, start=0):
            diff = target - n
            if diff in seen:
                return [seen[diff], i]
            else:
                seen[n] = i


        

        