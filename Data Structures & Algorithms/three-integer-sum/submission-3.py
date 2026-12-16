class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort
        # setup pointers and k 
        # 2pointer loop
        # return res

        nums.sort()
        res = []

        for key, val in enumerate(nums):
            if key > 0 and val == nums[key-1]:
                continue
            
            l = key +1
            r = len(nums)-1

            while l < r:
                _3sum = val + nums[l] + nums[r]

                if _3sum > 0:
                    r-=1
                elif _3sum < 0:
                    l +=1
                else:
                    res.append([val,nums[l],nums[r]])
                    l+=1
                    while l<r and nums[l] == nums[l-1]:
                        l +=1
        
        return res

 