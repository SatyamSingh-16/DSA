class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t):
            return False
        dicts = {}
        dictt = {}

        for ch in s:
            dicts[ch] = dicts.get(ch,0) + 1
        for ch in t:
            dictt[ch] = dictt.get(ch,0) + 1

        for key,value in dictt.items():
            if key in dicts:
                if dicts[key] == dictt[key]:
                    continue
                else:
                    return False
            else:
                return False
        
        return True
                
        