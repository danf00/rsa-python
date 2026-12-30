import hashlib
import struct
import sympy
import random
import math
import sys 
import ast
import json

args = sys.argv[1:]

with open("keys.json", "r", encoding="utf-8") as datei:
    keypairs = json.load(datei)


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
    p = sympy.randprime(10**100, 10**101)
    q = sympy.randprime(10**101, 10**102)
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
        self.r = pow(self.r, int(self.PrivateKey[1]), int(self.PrivateKey[0]))
        if self.PrivateKey == None:
            print("nachricht kann ohne PK nicht entschlüsselt werden")
            return 
        neu = []
        for s in self.nachricht:
            neu.append(pow(s, int(self.PrivateKey[1]), int(self.PrivateKey[0])))
        self.nachricht = neu

if not args:
    print("cli nötig")
    print("'create-key' --> erstellt ein key set für den sender")
    print("'encrypt' --> verschlüsselt eine nachricht mit dem PublicKey")

elif args[0] == "create-key":
    name = input("name der nachricht: ")
    PublicKey, PrivateKey = keys()
    keypairs[str(PublicKey)] = PrivateKey
    daten = {"PublicKey": PublicKey, "PrivateKey": None, "r" : None, "nachricht" : []}
    with open(name + ".json", "w", encoding="utf-8") as datei:
        json.dump(daten, datei, indent=4, ensure_ascii=False)

elif args[0] == "encrypt":
    name = input("name der nachricht: ")
    nachricht = list(input("nachricht: "))
    with open(name + ".json", "r", encoding="utf-8") as datei:
        daten = json.load(datei)
    mes = message(nachricht = list(nachricht),r = random.randint(100, 999), PublicKey=daten["PublicKey"])
    mes.verschieben()
    mes.verschlüsseln()
    daten["nachricht"] = mes.nachricht
    daten["r"] = mes.r
    with open(name + ".json", "w", encoding="utf-8") as datei:
        json.dump(daten, datei, indent=4, ensure_ascii=False)

elif args[0] == "decrypt":
    name = input("name der nachricht: ")
    with open(name + ".json", "r", encoding="utf-8") as datei:
        daten = json.load(datei)
    PublicKey="(" + str(daten["PublicKey"][0]) + ", " + str(daten["PublicKey"][1]) + ")"
    print(keypairs)
    print(PublicKey)
    msg = message(PublicKey=PublicKey, PrivateKey=(keypairs[PublicKey][0], keypairs[PublicKey][1]), r=daten["r"], nachricht=daten["nachricht"])
    msg.entschlüsseln()
    msg.z_verschieben()
    print("".join(msg.nachricht))

with open("keys.json", "w", encoding="utf-8") as datei:
    json.dump(keypairs, datei, indent=4, ensure_ascii=False)