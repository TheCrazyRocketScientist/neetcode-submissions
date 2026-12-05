class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total_sum = sum(nums)
        
        # Quick checks: 
        # 1. Total sum must be divisible by k
        # 2. Largest element cannot exceed the target sum
        if total_sum % k != 0 or max(nums) > total_sum // k:
            return False
        
        target = total_sum // k
        # Sort descending to process larger numbers first (better pruning)
        nums.sort(reverse=True)
        subsets = [0] * k

        def backtrack(i):
            # Base case: All numbers have been placed
            if i == len(nums):
                return True
            
            for j in range(k):
                # Check if nums[i] fits in the current subset
                if subsets[j] + nums[i] <= target:
                    subsets[j] += nums[i]
                    if backtrack(i + 1):
                        return True
                    subsets[j] -= nums[i] # Backtrack
                
                # Pruning 1: If the subset is empty, don't try putting the 
                # current number into subsequent empty subsets.
                if subsets[j] == 0:
                    break
            
            return False
            
        return backtrack(0)