class Solution(object):
    def removeDuplicates(self, arr):
        l = 1
        r = 1
        for l in range(l,len(arr)):
            if arr[l]!= arr[r - 1]:
                arr[r] = arr[l]
                r += 1
 
        return r
        

        