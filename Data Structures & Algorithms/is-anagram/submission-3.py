class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #first check if each string is the same lenght
        #the loop through one string count and put letters in a dictionary to store value and num
        #then check if both strings have same frequecny of each letter and same leters
        #if they do it is true otherwise false


        if len(s) != len(t):
            return False
        
        ReS = {}
        ReT = {}

        for i in range(len(s)):
            ReS[s[i]] = 1 + ReS.get(s[i], 0)
            ReT[t[i]] = 1 + ReT.get(t[i], 0)
        
        for i in ReS:
            if ReS[i] != ReT.get(i,0):
                return False
        return True
