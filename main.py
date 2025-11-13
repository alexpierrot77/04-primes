"""Module principal pour tester la fonction isprime."""
from math import sqrt

#### Fonction secondaire


def isprime(p):
    """
    Vérifie si un nombre est premier.

    Args:
        p (int): nombre à tester
        t (int): racine carrée de p arrondie à l'entier supérieur
    Returns:
        True si p est un nombre premier, False sinon
    """
    if p<=1 :
        return False
    t = int(sqrt(p))+1
    for i in range(2, t):
        if p % i == 0:
            return False
    return True

#### Fonction principale


def main():
    """Fonction principale pour tester isprime."""
    # vos appels à la fonction secondaire ici
    print(isprime(7))  # True
    print(isprime(8))  # False

    for n in range(100):
        if isprime(n):
            print(n, end=", ")

    print()


if __name__ == "__main__":
    main()
