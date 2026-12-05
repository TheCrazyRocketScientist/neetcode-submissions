class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        
        def genBuckets(i,buckets,target):

            if i >= len(nums):
                for s in buckets:
                    if s != target:
                        return False
                return True
            
            for j in range(k):

                if buckets[j]+nums[i] > target:
                    continue

                buckets[j] += nums[i]

                if genBuckets(i+1,buckets,target):
                    return True

                buckets[j] -= nums[i]

                if buckets[j] == 0:
                    break

            return False

        buckets = [0 for _ in range(k)]
        bucket_sum = sum(nums)

        if bucket_sum%k != 0:
            return False

        target = bucket_sum//k
        nums.sort()
        nums = nums[::-1]

        if nums[0] > target:
            return False

        return genBuckets(0,buckets,target)


