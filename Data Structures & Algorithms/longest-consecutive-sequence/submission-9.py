class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        record = 0
        for n in numsSet:
            longest = 1
            if (n - 1) not in numsSet:
                i = n
                while (i + 1) in numsSet:
                    longest += 1
                    i += 1
            if longest > record:
                record = longest
        return record 
        
               
         