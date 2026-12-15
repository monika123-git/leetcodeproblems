class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        score=[0]*n
        for a,b in trust:
            score[a-1]-=1
            score[b-1]+=1
        for i in range(n):
            if score[i]==n-1:
                return i+1
        return -1
        