class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        l, r = 0, len(s1)-1
        count1 = Counter(s1)
        count2 = {}

        for i in s2[l:r+1]:
            count2[i] = count2.get(i,0)+1

        while r < len(s2):
            print(count2)
            if count1 == count2:
                return True
            count2[s2[l]] = count2[s2[l]] - 1
            if count2[s2[l]] == 0:
                del count2[s2[l]]
            if r+1<len(s2):
                count2[s2[r+1]] = count2.get(s2[r+1],0) + 1
            l += 1
            r += 1

        return False