class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers)-1
        while(i < j):
            curr = numbers[i]
            while(numbers[i]+numbers[j] != target and i < j):
                print(str(i)+" "+str(j))
                j = j-1
            if(numbers[i]+numbers[j] == target):
                return [i+1,j+1]
            i += 1
            j = len(numbers)-1



            


        