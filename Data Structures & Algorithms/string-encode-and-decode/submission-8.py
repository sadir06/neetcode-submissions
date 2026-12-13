class Solution:

    def encode(self, strs: List[str]) -> str:
        output_string = ""
        for string in strs:
            length = len(string)
            output_string += f"{length}#"
            output_string += string
        return output_string
        
    def decode(self, s: str) -> List[str]:
        output = []
        i = 0
        while i < len(s):
            num = ""
            final_str = ""
            while i < len(s) and s[i] != "#":
                num += s[i]
                i += 1
            i += 1 # Skip the hastg
            final_str = s[i : i + int(num)]
            i += int(num)
            output.append(final_str)
            
        return output