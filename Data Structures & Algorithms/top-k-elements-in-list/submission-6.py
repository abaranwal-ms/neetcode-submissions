class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = [0] * 2001
        # -1000 + 1000 = 0
        #  1000 + 1000 = 2000

        for num in nums:
            freq[num+1000] += 1
        
        countIndex = [0] * (1 + len(nums))

        for idx in range(0, 2001):
            #idx 2 freqVal 0 or 2 with freq 5
            freqVal = freq[idx]

            if freqVal == 0:
                continue
            #print(str(idx)+" :: freq = "+str(freqVal))
            
            if countIndex[freqVal] == 0:
                countIndex[freqVal] = [idx-1000]

            else:
                countIndex[freqVal].append(idx-1000)

           # print (countIndex[freqVal])

        #print(countIndex)

        res = []

        for countFreq in range(len(nums), 0, -1):
            #print(countFreq)
            #add value but do not exceed k len for res
            budget = k - len(res)

            if countIndex[countFreq] == 0:
                continue

            numItemsAtThisFreq = len(countIndex[countFreq])

            #print("I have these numbers" + str(countIndex[countFreq]) + "with freq" + str(countFreq))

            if (budget >= numItemsAtThisFreq):
                res.extend(countIndex[countFreq])
            else:
                res.extend(countIndex[countFreq][:budget])
                break
        
        return res
        
        '''
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        res = []

        #freq.sort()

        heap = []

        for (key, count) in freq.items():
            heapq.heappush(heap, (count, key))
            if(len(heap)>k):
                heapq.heappop(heap)

        res = []

        for i in range(0, k):
            res.append(heapq.heappop(heap)[1])

        return res

        
        tp = []
        
        for (key, value) in freq.items():
            tp.append([value, key])
        tp.sort()

        res = []

        while len(res) < k:
            res.append(tp.pop()[1])

        return res
        '''