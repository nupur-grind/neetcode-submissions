class Solution:
    def canChange(self, start: str, target: str) -> bool:
        # cases to handle: 
        # i == n and j == n (end element): true
        # i = L and i <j : false
        # i = R and i > j : false
        # if i != j : false
        
        # loop both < n: then skip _ :
        # so loop i = _ and i < n : i+=1, same for j

        i = 0
        j = 0
        n = len(start)

        while i < n and j < n:

            # loops to skip _
            while i < n and start[i] == "_":
                i += 1
            while j < n and target[j] == "_":
                j += 1
            
            # handling cases
            if i == n and j == n:
                return i == n and j == n 
            if start[i] != target[j]:
                return False
    
            if start[i] == "L" and i < j :
                return False
            if start[i] == "R" and i > j :
                return False
            
            # increment for the L, R values i and j 
            i += 1
            j += 1
        return True

        
