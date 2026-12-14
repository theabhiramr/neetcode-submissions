class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sFreq = Counter(s)
        tFreq = Counter(t)

        for c, f in sFreq.items():
            if not tFreq[c] or tFreq[c] != f or len(sFreq) != len(tFreq):
                return False
        
        return True
        