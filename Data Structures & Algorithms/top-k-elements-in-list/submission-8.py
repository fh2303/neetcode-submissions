class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numFreq = {}
        for i in range(len(nums)):
            if nums[i] in numFreq:
                numFreq[nums[i]]+=1
            else:
                numFreq[nums[i]]=1
        
        freqBuckets = {}
        for key, val in numFreq.items():
            if val in freqBuckets:
                freqBuckets[val].append(key)
            else:
                freqBuckets[val]=[key]
        
        result = []
        for freq in sorted(freqBuckets.keys(), reverse=True):
            for num in freqBuckets[freq]:
                result.append(num)
                if len(result)==k:
                    return result

        return fList[0:k]
