class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set() #create the set
        for num in nums: #loop
            if num in seen: #if number already there (duplicate)
                return True
            seen.add(num)
        return False
        