import hashlib
import struct
import sympy
import random
import math

def hash(r, s):
    data = struct.pack("<qq", r, s)
    digest = hashlib.sha256(data).digest()
    return int.from_bytes(digest[:8], "big")

def zufällig_teilerfremd(Phi: int):
    while True:
        e = random.randrange(2, Phi)
        if math.gcd(Phi, e) == 1:
            return e

def Phi(p, q):
    return (p-1)*(q-1)

def keys():
    p = sympy.randprime(10**19, 10**20)
    q = sympy.randprime(10**19, 10**20)
    n = p * q
    phi = Phi(p, q)
    e = zufällig_teilerfremd(phi)
    d = pow(e, -1, phi)
    return (n, e), (n, d)

class message:

    def __init__(self, PublicKey: tuple, r: int, nachricht: list, PrivateKey = None, verschoben=False):
        self.PublicKey = PublicKey
        self.PrivateKey = PrivateKey
        self.r = r
        self.nachricht = nachricht
        self.verschoben = verschoben
    def z_verschieben(self):
        decrypted = []
        for idx, s in enumerate(self.nachricht):
            vers = hash(self.r, idx) % 26
            neu = chr(s - vers)
            decrypted.append(neu)
        self.nachricht = decrypted

    def verschieben(self):
        encrypted = []
        for idx, s in enumerate(self.nachricht):
            vers = hash(self.r, idx) % 26
            neu = ord(s) + vers
            encrypted.append(neu)
        self.nachricht = encrypted

    def verschlüsseln(self):
        neu = []
        for s in self.nachricht:
            neu.append(pow(s, int(self.PublicKey[1]), int(self.PublicKey[0])))
        self.nachricht = neu
        self.r = pow(self.r, int(self.PublicKey[1]), int(self.PublicKey[0]))

    def entschlüsseln(self):
        if self.PrivateKey == None:
            print("nachricht kann ohne PK nicht entschlüsselt werden")
            return 
        neu = []
        for s in self.nachricht:
            neu.append(pow(s, int(self.PrivateKey[1]), int(self.PrivateKey[0])))
        self.nachricht = neu
        self.r = pow(self.r, int(self.PrivateKey[1]), int(self.PrivateKey[0]))

PublicKey, PrivateKey = keys()

nachricht = message(PublicKey, 4, ['o', 'h', 'l'], verschoben=False, PrivateKey=PrivateKey)

nachricht.verschieben()

print(nachricht.nachricht)

nachricht.verschlüsseln()

print(nachricht.nachricht)

nachricht.entschlüsseln()

print(nachricht.nachricht)

nachricht.z_verschieben()

print(nachricht.nachricht)