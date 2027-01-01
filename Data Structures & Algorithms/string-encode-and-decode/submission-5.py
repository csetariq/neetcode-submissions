class Solution:

    def encode(self, strs: List[str]) -> str:
        ba = bytearray()

        for s in strs:
            b = s.encode('utf-8')
            ba.extend(len(b).to_bytes(4, "big"))
            ba.extend(b)

        return ba.hex()

    def decode(self, s: str) -> List[str]:
        b = bytes.fromhex(s)

        res = []
        i = 0
        while i < len(b):
            l = int.from_bytes(b[i : i + 4], "big")
            i += 4

            res.append(b[i : i + l].decode('utf-8'))
            i += l
        
        return res