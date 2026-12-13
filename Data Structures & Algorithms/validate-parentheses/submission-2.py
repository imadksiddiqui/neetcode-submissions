class Solution:
    def isValid(self, s: str) -> bool:
        res = []
        maps = {'}':'{', ']':'[', ')':'('}

        for x in s:
            if x in maps.values():
                res.append(x)
            elif res and maps[x] == res[-1]:
                res.pop()
            else:
                return False
            print(res)

        return len(res)==0 
            