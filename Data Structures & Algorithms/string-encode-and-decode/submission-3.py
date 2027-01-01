class Solution:

    def encode(self, strs: List[str]) -> str:
        ba = bytearray()

        for s in strs:
            ba.append(len(s))
            ba.extend(s.encode('ascii'))

        return ba.hex()

    def decode(self, s: str) -> List[str]:
        ba = bytearray.fromhex(s)

        res = []
        i = 0
        while i < len(ba):
            l = ba[i]
            i += 1

            res.append(ba[i : i + l].decode('ascii'))
            i += l
        
        return res