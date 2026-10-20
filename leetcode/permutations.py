# date: 2025-08-19
# time: 15:
class Solution:
    def permute(self, a: List[int]) -> List[List[int]]:
        return [a] if len(a) == 1 else [[v] + x for i, v in enumerate(a) for x in self.permute(a[:i] + a[i+1:])]

