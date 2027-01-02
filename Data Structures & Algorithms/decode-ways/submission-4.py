class Solution:
    def numDecodings(self, s: str) -> int:
        
        dp = {len(s):1}

        # so dp is basically multiplying over one another and getting it done

        # start with for loop at beginning and the formula basically is dp[i] = dp[i+1] + dp[i+2]  
        def dfs(i):
            # if the combination (or position) has ever been done before skip it and find the recorded memory so you dont have to do it again
            if i in dp:
                return dp[i]
            # edge case that returns zero
            if s[i] == "0":
                return 0
            
            # multiple routes can give us soltions so take the sum of them
            summation = 0
            
            # basically if the length is valid enough (has another) and its next 
            if i+1<len(s) and int(s[i:i+2]) < 27:
                summation += dfs(i+2) 
            
            summation += dfs(i+1)
            
            dp[i] = summation
            
            return summation
        
        return dfs(0)

        





        