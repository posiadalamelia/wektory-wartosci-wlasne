import random

import numpy as np
def wektory_wartosci_wlasne(A):
    A = np.array(A)
    n = len(A)

    #Wybieram niezerowy wektor
    b = np.zeros(n)
    b[0]=1

    #Tworzę macierz lewej strony równania
    left_side = np.zeros((n,n))
    for i in range(n):
        left_side[:, i] = np.dot(np.linalg.matrix_power(A, n-i-1),b)

    #Tworzę macierz prawej strony równania
    right_side = -np.dot(np.linalg.matrix_power(A,n),b)

    #Rozwiązuję równanie za pomocą Eliminacji Gaussa
    solution = EliminacjaGaussa(left_side, right_side)

    #Dodaje do współczynnikow współczynnik przy najwyższej potędze i wypisuję powstałe równanie charakterystyczne
    wspolczynniki = np.insert(solution, 0, 1)
    print("Równanie charakterystyczne:")
    wypisz_rownanie(wspolczynniki)

    #Znajduję pieriwastki równania i stosuję metodę deflacji
    wartosci_wlasne = []
    for _ in range(len(wspolczynniki) - 1):
        x0, x1 = random.sample(range(-100,100),2)
        pierwiastek = metoda_siecznych(wspolczynniki, x0, x1)
        wartosci_wlasne.append(pierwiastek)
        wspolczynniki = metoda_deflacji(wspolczynniki, pierwiastek)

    print("Wartości własne:", wartosci_wlasne)

    #Porownuję z wartościami wyliczonymi przez wbudowaną funkcję
    wartosci_wlasne_np, wektory_wlasne_np = np.linalg.eig(A)
    print("Wartości własne numpy: ", wartosci_wlasne_np)

def EliminacjaGaussa(macierz, b):
    n = len(macierz)
    macierz = macierz.astype(float)
    b = b.astype(float)

    for i in range(n - 1):
        for j in range(i + 1, n):
            if macierz[i][i] == 0:
                macierz[i][i] = 1.0e-10
            mnoznik = macierz[j][i] / macierz[i][i]
            for k in range(i, n):
                macierz[j][k] -= mnoznik * macierz[i][k]
            b[j] -= mnoznik * b[i]

    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        suma = 0
        for k in range(i + 1, n):
            suma += macierz[i][k] * x[k]
        x[i] = (b[i] - suma) / macierz[i][i]
    return x

def wypisz_rownanie(lista):
    n = len(lista) - 1
    wielomian = f"λ^{n}"
    for i in range(n):
        wspolczynnik = round(lista[i + 1], 2)
        if wspolczynnik >= 0:
            wielomian += "+"
        wielomian += f"{wspolczynnik}λ^{n - i - 1}"
    print(wielomian + " = 0")


def metoda_siecznych(wspolczynniki, x0, x1, tol=1e-7, max_iter=100):
    def f(x):
        return np.polyval(wspolczynniki, x)

    for _ in range(max_iter):
        f_x0 = f(x0)
        f_x1 = f(x1)
        if abs(f_x1 - f_x0) < tol:
            break
        x2 = (x0 * f_x1 - x1 * f_x0) / (f_x1 - f_x0)
        x0, x1 = x1, x2
        if abs(x1 - x0) < tol:
            break
    return round(x1, 2)

def metoda_deflacji(wspolczynniki, pierwiastek):
    n = len(wspolczynniki)
    nowe_wspolczynniki = [0] * (n - 1)
    nowe_wspolczynniki[0] = wspolczynniki[0]

    for i in range(1, n - 1):
        nowe_wspolczynniki[i] = wspolczynniki[i] + pierwiastek * nowe_wspolczynniki[i - 1]
    return nowe_wspolczynniki

A0 = [[1,2],[2,1]]

A1 = [[2, 1, 0],
     [1, 4, 1],
     [0, 1, 2]]

A2 =[[5,1,2,3],[1,4,1,0],[2,1,3,1],[3,0,1,2]]

wektory_wartosci_wlasne(A0)
# print("--------------------------------------------")
# wektory_wartosci_wlasne(A1)
# print("--------------------------------------------")
# wektory_wartosci_wlasne(A2)

