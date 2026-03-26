# Wyznaczanie wartości i wektorów własnych macierzy (Python)

## Opis projektu
Stworzono funkcję do znajdowania wartości i wektorów własnych macierzy kwadratowej `A` metodą charakterystyczną, z wykorzystaniem metody siecznych i deflacji.  

Funkcja `wektory_wartosci_wlasne`:

- `A` – macierz kwadratowa n×n (zaleca się testowanie na macierzach symetrycznych i z rzeczywistymi wartościami)  
- Tworzy równanie charakterystyczne macierzy `A`  
- Rozwiązuje układ równań przy użyciu eliminacji Gaussa  
- Znajduje kolejne pierwiastki równania charakterystycznego metodą siecznych  
- Stosuje metodę deflacji, aby uzyskać wszystkie wartości własne  
- Porównuje wyniki z wbudowaną funkcją `numpy.linalg.eig`  

## Technologie

- Python 3  
- NumPy (obliczenia macierzowe i wielomiany)  
- Losowe inicjalizacje do metody siecznych (biblioteka `random`)  

## Działanie programu

1. Program wybiera niezerowy wektor `b` i tworzy macierz lewej strony równania.  
2. Tworzy układ równań `left_side * solution = right_side` dla równania charakterystycznego.  
3. Rozwiązuje układ równania metodą eliminacji Gaussa.  
4. Otrzymuje wielomian charakterystyczny macierzy.  
5. Kolejno znajduje pierwiastki równania charakterystycznego metodą siecznych.  
6. Stosuje deflację wielomianu, aby uzyskać kolejne pierwiastki.  
7. Wyświetla wartości własne i porównuje z wynikami funkcji `numpy.linalg.eig`.  

## Struktura projektu
```
wektory_wartosci_wlasne/
├── wektory_wartosci_wlasne.py
├── README.md
```

## Przykładowe użycie

```python
from wektory_wartosci_wlasne import wektory_wartosci_wlasne

A0 = [[1, 2],
      [2, 1]]

A1 = [[2, 1, 0],
      [1, 4, 1],
      [0, 1, 2]]

wektory_wartosci_wlasne(A0)
# wektory_wartosci_wlasne(A1)
```

## Przykładowy wynik
Równanie charakterystyczne:
λ^2-3λ-3 = 0  \
Wartości własne: [3.0, -1.0] \
Wartości własne numpy: [3.0, -1.0]