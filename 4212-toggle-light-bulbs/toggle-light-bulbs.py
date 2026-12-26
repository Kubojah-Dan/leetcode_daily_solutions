class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = {}
        for bulb in bulbs:
            freq[bulb] = freq.get(bulb, 0) + 1

        ans = [k for k, v in freq.items() if v % 2 == 1]
        return sorted(ans)