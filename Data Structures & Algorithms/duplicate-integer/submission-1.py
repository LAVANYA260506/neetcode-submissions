from collections import Counter
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        freq = Counter(nums)

        for key , value in freq.items():
            if value>=2:
                return True
        return False