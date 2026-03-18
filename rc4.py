class RC4:
    def __init__(self, key, n=10):
        self.n = n
        self.key = key
        self.s = self._ksa()

    def _ksa(self):
        """Key-Scheduling Algorithm (KSA)"""
        s = list(range(self.n))
        j = 0
        for i in range(self.n):
            j = (j + s[i] + self.key[i % len(self.key)]) % self.n
            s[i], s[j] = s[j], s[i]
        return s

    def get_keystream(self, length):
        """Pseudo-Random Generation Algorithm (PRGA)"""
        i = 0
        j = 0
        s_mod = self.s[:]
        keystream = []
        for _ in range(length):
            i = (i + 1) % self.n
            j = (j + s_mod[i]) % self.n
            s_mod[i], s_mod[j] = s_mod[j], s_mod[i]
            t = (s_mod[i] + s_mod[j]) % self.n
            keystream.append(s_mod[t])
        return keystream

    def crypt(self, text):
        """Mã hóa hoặc Giải mã (vì XOR là hai chiều)"""
        keystream = self.get_keystream(len(text))
        res = []
        for char, k_val in zip(text, keystream):
            res.append(ord(char) ^ k_val)
        return res, keystream