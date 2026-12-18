class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ''
        for s in strs:
            encoded_string += str(len(s)) + '#' + s

        return encoded_string


    def decode(self, s: str) -> List[str]:

        decoded_strs = []
        i = 0

        while len(s) > i:

            separator = s.find('#',i)

            len_str = int(s[i:separator])

            decoded_strs.append(s[separator+1:separator+1+len_str])

            i = len_str+separator+1

        return decoded_strs