class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels = {'a', 'e', 'i', 'o', 'u'}

        is_valid = [0 for _ in range(len(words))]
        for i, w in enumerate(words):
            if w[0] in vowels and w[-1] in vowels:
                is_valid[i] = 1
        
        result = []
        for l, r in queries:
            result.append(sum(is_valid[l: r + 1]))

        return result 