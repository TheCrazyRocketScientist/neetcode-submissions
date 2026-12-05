class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        # 1. Helper: This part is PERFECT now. Good job.
        def binSearch(target, i, j):
            while i <= j:
                mid = (i + j) // 2
                if nums[mid] == target:
                    return mid
                elif target > nums[mid]:
                    i = mid + 1
                else:
                    j = mid - 1
            return -1

        # 2. Find Pivot (The logic you were struggling with)
        i, j = 0, len(nums) - 1
        
        while i < j:
            mid = (i + j) // 2
            # SIMPLIFY: Just check if the middle is bigger than the end.
            # If 5 > 2, the cliff is to the right.
            if nums[mid] > nums[j]:
                i = mid + 1      # Fix 1: Must be +1 to avoid TLE
            else:
                j = mid          # Fix 2: Must be mid to keep the pivot
        
        pivot = i  # 'i' is now the index of the minimum value (The Pivot)
        
        # 3. Choose the Correct Search Zone
        
        # Scenario A: Target is the pivot itself
        if nums[pivot] == target:
            return pivot
            
        # Scenario B: Array wasn't rotated (e.g. [1, 2, 3]), pivot is 0
        if pivot == 0:
            return binSearch(target, 0, len(nums) - 1)
            
        # Scenario C: Target is in the Right Sorted Side (Small Numbers)
        # e.g. [4, 5, 6, 0, 1, 2], target = 1. Pivot is index 3 (value 0).
        # Is 1 between 0 and 2? Yes.
        if target >= nums[pivot] and target <= nums[len(nums) - 1]:
            return binSearch(target, pivot, len(nums) - 1)
            
        # Scenario D: Target is in the Left Sorted Side (Big Numbers)
        else:
            return binSearch(target, 0, pivot - 1)