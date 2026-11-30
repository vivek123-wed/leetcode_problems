class Solution:
    def checkRecord(self, s: str) -> bool:
        a_count = 0
        l_count = 0        
        for char in s:
            if char == 'A':
                a_count += 1
                l_count = 0 
            elif char == 'L':
                l_count += 1
                if l_count > 2:  
                    return False
            else:
                l_count = 0             
            if a_count > 1:  
                return False        
        return True