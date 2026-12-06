class Solution:

    def encode(self, strs: List[str]) -> str:
        array = []        
        for i in strs:
            size = len(i)
            array.append(str(size))
            array.append("#")
            array.append(i)

        encoded_string = "".join(array)
        return encoded_string;

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1

            length = int(s[i:j]) # The length of the number of size can be multiple digits
            theString = s[j + 1 : j+1 + length]
            result.append(theString)
            i = j + 1 + length

        return result



