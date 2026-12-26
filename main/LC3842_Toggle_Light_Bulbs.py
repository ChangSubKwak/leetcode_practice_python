class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        s = set()
        for b in bulbs:
            if b in s:
                s.remove(b)
                continue
            s.add(b)

        # l = list(s)
        # print(l)

        return sorted(s)