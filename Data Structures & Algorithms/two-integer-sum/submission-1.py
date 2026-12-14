class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        result = []
        hashmap = {}

        for key, value in enumerate(nums):
            ans = target - value

            if ans in hashmap:

                return [hashmap[ans],key]

            hashmap[value]= key



        