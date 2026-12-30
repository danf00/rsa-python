import math
import random
import sympy
import ast


def zufällig_teilerfremd(Phi: int):
    while True:
        e = random.randrange(2, Phi)
        if math.gcd(Phi, e) == 1:
            return e

def Phi(p, q):
    return (p-1)*(q-1)

def verschlüsseln(nachricht, n, e):
    return pow(int(nachricht), int(e), int(n))

def entschlüsseln(nachricht, n, d):
    return pow(int(nachricht), int(d), int(n))


print("1 | privateKey&publicKey erstellen")
print("2 | nachricht entschlüsseln")
print("3 | Mit PuclicKey und nachricht verschlüsseln")

option = input("Option:-")

if option == "1":
    p = sympy.randprime(10**19, 10*20)
    q = sympy.randprime(10**19, 10*20)
    n = p*q
    phi = Phi(p, q)
    e = zufällig_teilerfremd(phi)
    d = pow(e, -1, phi)
    print((n, e), "--> (n, e) | ### öffentlich")
    print((n, d), "--> (n, d) | ### geheim")
elif option == "2":
    privateKey = input("PrivateKey: ")
    nachricht = input("nachricht: ")

    privateKey = ast.literal_eval(privateKey)
    
    print(entschlüsseln(nachricht, privateKey[0], privateKey[1]))
elif option == "3":
    nachricht = input("nachricht: ")
    nachricht = nachricht.split(",")
    print(verschlüsseln(nachricht[0], nachricht[1], nachricht[2]))