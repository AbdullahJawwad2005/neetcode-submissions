class Solution:
    def minWindow(self, s: str, t: str) -> str:
        ls = len(s)
        lt = len(t)

        if lt > ls or not t:
            return ""

        # Create hashmaps
        t_count = {}
        s_count = {}

        for c in t:
            t_count[c] = t_count.get(c, 0) + 1

        have = 0
        need = len(t_count)

        left = 0
        min_len = float("inf")
        res = [-1, -1]

        for right in range(ls):
            # Add character to window
            c = s[right]
            s_count[c] = s_count.get(c, 0) + 1

            # Check if character requirement is satisfied
            if c in t_count and s_count[c] == t_count[c]:
                have += 1

            # Shrink while window is valid
            while have == need:

                # Record smallest valid window
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    res = [left, right]

                # Remove leftmost character
                c = s[left]
                s_count[c] -= 1

                # Check if requirement is no longer satisfied
                if c in t_count and s_count[c] < t_count[c]:
                    have -= 1

                left += 1

        l, r = res

        return s[l:r + 1] if min_len != float("inf") else ""