class Solution:
    def trap(self, height: List[int]) -> int:
        # easier than prev submission
        # 2 pointer

        l = 0
        r = len(height)-1 
        maxLval = height[l]
        maxRval = height[r]
        water = 0

        while l < r: 
            if maxLval < maxRval:
                l +=1
                maxLval = max(maxLval, height[l]) #max L and curr L
                water += (maxLval - height[l])

            else:
                r -=1
                maxRval = max (maxRval, height[r])
                water += (maxRval - height[r])
            
        return water






                
            
