import math
import random

def zufällig_teilerfremd(Phi: int):
    while True:
        e = random.randrange(2, Phi)
        if math.gcd(Phi, e) == 1:
            return e

def Phi(p, q):
    return (p-1)*(q-1)

p = 7
q = 11
n = p * q

phi = Phi(p, q)
e = zufällig_teilerfremd(phi)
d = pow(e, -1, phi)

PublicKey = (n, e)
PrivatKey = (n, d)

print()