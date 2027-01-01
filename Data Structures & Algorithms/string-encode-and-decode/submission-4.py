class Solution:

    def encode(self, strs: List[str]) -> str:
        ba = bytearray()

        for s in strs:
            b = s.encode('utf-8')
            ba.append(len(b))
            ba.extend(b)

        return ba.hex()

    def decode(self, s: str) -> List[str]:
        ba = bytearray.fromhex(s)

        res = []
        i = 0
        while i < len(ba):
            l = ba[i]
            i += 1

            res.append(ba[i : i + l].decode('utf-8'))
            i += l
        
        return res