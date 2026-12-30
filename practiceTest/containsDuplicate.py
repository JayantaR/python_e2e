from typing import List

class Solution:
    def containsduplicate(self, nums: List[int]) -> bool:
        hashset = set()
        for num in nums:
            if num in hashset:
                return True
            hashset.add(num)
        return False

solution = Solution()
print(solution.containsduplicate([1,2,3,3,4]))
print(solution.containsduplicate([1,2,3,5,4]))