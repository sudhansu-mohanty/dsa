class Solution:

    def encode(self, strs: list[str]) -> str:
        final_string = ""
        for word in strs:
            length = len(word)
            # Delimiter = *
            final_string += str(length)+"*"+word
        return final_string

# uses two pointers

    def decode(self, s: str) -> list[str]:
        final_list = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "*":
                j += 1
            length = int(s[i:j])
            word = s[j+1: j+1+length]
            final_list.append(word)
            i = j+1+length
        return final_list


print(Solution().encode(["cat", "he#llo", "orangejuice"]))
print(Solution().decode("3*cat6*he#llo11*orangejuice"))
