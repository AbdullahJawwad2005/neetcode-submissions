class Solution:
    def numDecodings(self, s: str) -> int:
        
        dp = {len(s):1}

        # so dp is basically multiplying over one another and getting it done

        # start with for loop at beginning and the formula basically is dp[i] = dp[i+1] + dp[i+2]  
        def dfs(i):
            if i in dp:
                return dp[i]
            if s[i] == "0":
                return 0
            
            summation = 0
            
            if i+1<len(s) and 10 <= int(s[i:i+2]) < 27:
                summation += dfs(i+2) 
            
            summation += dfs(i+1)
            
            dp[i] = summation
            
            return summation
        
        return dfs(0)

        





        