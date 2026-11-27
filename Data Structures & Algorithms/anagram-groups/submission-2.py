class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        frequency = {}

        for string in strs:
            key = "".join(sorted(string))
            if key in frequency:
                frequency[key].append(string)
            else:
                frequency[key] = [string]

        return list(frequency.values())
        