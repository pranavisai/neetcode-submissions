class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        l = set()
        for i in range(len(nums)):
            if nums[i] in l:
                return True
            else:
                l.add(nums[i])
                if len(l) > k:
                    l.remove(nums[i-k])
        return False   