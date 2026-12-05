from typing import List

class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        if not matchsticks or len(matchsticks) < 4:
            return False
        
        total = sum(matchsticks)
        if total % 4 != 0:
            return False
        
        target = total // 4
        matchsticks.sort(reverse=True)   # crucial pruning step
        
        # Early fail: largest stick longer than target
        if matchsticks[0] > target:
            return False
        
        sides = [0] * 4
        
        def backtrack(index: int) -> bool:
            if index == len(matchsticks):
                return True
            
            for i in range(4):
                if sides[i] + matchsticks[index] <= target:
                    sides[i] += matchsticks[index]
                    
                    if backtrack(index + 1):
                        return True
                    
                    sides[i] -= matchsticks[index]
                
                # Critical pruning: avoid duplicate side states
                if sides[i] == 0:
                    break
            
            return False
        
        return backtrack(0)