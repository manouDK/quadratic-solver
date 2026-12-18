import math

def resoudre_equation(a, b, c):
    if a == 0:
        if b == 0:
            if c == 0:
                print("Une infinité de solutions.")
            else:
                print("Aucune solution.")
        else:
            x = -c / b
            print("Une solution réelle : x =", x)
    else:
        delta = b**2 - 4*a*c

        if delta > 0:
            x1 = (-b - math.sqrt(delta)) / (2*a)
            x2 = (-b + math.sqrt(delta)) / (2*a)

            print("Deux solutions réelles distinctes :")
            print("x1 =", x1)
            print("x2 =", x2)

        elif delta == 0:
            x = -b / (2*a)
            print("Une solution réelle double : x =", x)

        else:
            print("Aucune solution réelle.")


a = float(input("Entrez la valeur de a : "))
b = float(input("Entrez la valeur de b : "))
c = float(input("Entrez la valeur de c : "))

resoudre_equation(a, b, c)