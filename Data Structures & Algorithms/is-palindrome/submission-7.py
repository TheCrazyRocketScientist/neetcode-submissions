class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s)-1
        while (i < j):
            print("1 i"+str(i)+" j "+str(j)+" "+s[i]+" "+s[j])
            while(s[i].isalnum() == False and i < j):
                i +=1
            while(s[j].isalnum() == False) and i < j:
                j -=1
            print("2 i "+str(i)+" j "+str(j)+" "+s[i]+" "+s[j])
            if(s[i].lower() == s[j].lower()):
                i += 1
                j -= 1
                print("ok")
            else:
                print("not ok")
                return False
        return True