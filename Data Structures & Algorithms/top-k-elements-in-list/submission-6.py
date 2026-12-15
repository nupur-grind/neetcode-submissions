class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
# Bucket sort
# a distribution-based sorting algorithm that groups elements into several "buckets," sorts each bucket individually, and then combines them back into a single sorted list
   
        # dict -> in dict[element]= reps
        # freqent sorted list idx = reps and store element on that idx
        # loop reverse freqlist and add to res, and if loop = k stop and return res
        ### since O(n) we will create the freqent list len of dict 

        hashdict = {}
        freq = [[]for i in range(len(nums)+1)]
        res = []

        for element in nums:
            hashdict[element] = 1 + hashdict.get(element,0)
        # print("dict ", hashdict)

        for element, count in hashdict.items():
            freq[count].append(element)
        # print("list ", freq)

        for i in range(len(freq)-1,0,-1):
            for element in freq[i]:
                res.append(element)
                if len(res) == k:
                    return res
                    # break but only stops inner loop, harmlessly completing the outer loop so return here instead of break.
                
        
        








