class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        res = []

        #freq.sort()

        tp = []
        
        for (key, value) in freq.items():
            tp.append([value, key])
        tp.sort()

        res = []

        while len(res) < k:
            res.append(tp.pop()[1])

        return res
