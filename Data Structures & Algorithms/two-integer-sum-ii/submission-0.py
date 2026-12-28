class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        st = 0
        en = len(numbers) - 1

        while (st <= en):
            csum = numbers[st] + numbers[en]

            if csum == target:
                return [st + 1, en + 1]
            elif csum > target:
                en -= 1
            else:
                st += 1

           
        return [-1, -1]