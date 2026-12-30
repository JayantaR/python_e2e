from typing import List


class twosums:
    def twosumcheck(self, nums: List[int], target: int)-> List[int]:
        seen={}
        for i, num in enumerate(nums):
            difference = target-num
            if difference in seen:
                return [seen[difference], i]
            seen[num]=i
solution = twosums()
print(solution.twosumcheck([3,2,3,4], 6))