class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        s1 = {}
        for i in range(len(nums)):
            m = nums[i]
            if m in s1:
                if abs(i - s1[m]) <= k:
                    return True
            s1[m] = i
        return False     