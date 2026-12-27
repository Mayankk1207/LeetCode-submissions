class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = set()
        for x in bulbs:
            if x in res:
                res.remove(x)
            else:
                res.add(x)

        return sorted(list(res))

        