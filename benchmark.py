import time
from mochila import mochila_recursiva, mochila_memo, mochila_tabulacion
from cambio import cambio_recursivo, cambio_memo, cambio_tabulacion
from lcsq import lcsq_recursiva, lcsq_memo, lcsq_tabulacion
from lcs import lcs_recursiva, lcs_memo, lcs_tabulacion

def medir(func, *args):
    inicio = time.perf_counter()
    resultado = func(*args)
    fin = time.perf_counter()
    tiempo_ms = (fin - inicio) * 1000
    return resultado, tiempo_ms

def ejecutar_pruebas():
    print(f"{'Problema':<12} | {'Versión':<14} | {'Resultado':<10} | {'Tiempo (ms)':<12}")
    print("-" * 58)

    # 1. Mochila (20 objetos, capacidad 50)
    pesos = [2, 3, 4, 5, 9, 7, 3, 6, 8, 2, 4, 5, 6, 7, 3, 4, 8, 5, 6, 2]
    valores = [3, 4, 5, 8, 10, 9, 4, 7, 11, 2, 6, 7, 8, 10, 5, 6, 12, 7, 9, 3]
    cap = 50
    n_m = len(valores)
    for nombre, fn, args in [
        ("Recursiva", mochila_recursiva, (pesos, valores, cap, n_m)),
        ("Memoización", mochila_memo, (pesos, valores, cap, n_m)),
        ("Tabulación", mochila_tabulacion, (pesos, valores, cap)),
    ]:
        res, t = medir(fn, *args)
        print(f"{'Mochila':<12} | {nombre:<14} | {res:<10} | {t:<12.4f}")

    # 2. Cambio (monto 30 con monedas [1, 3, 4])
    monedas = [1, 3, 4]
    monto = 30
    for nombre, fn, args in [
        ("Recursiva", cambio_recursivo, (monedas, monto)),
        ("Memoización", cambio_memo, (monedas, monto)),
        ("Tabulación", cambio_tabulacion, (monedas, monto)),
    ]:
        res, t = medir(fn, *args)
        print(f"{'Cambio':<12} | {nombre:<14} | {res:<10} | {t:<12.4f}")

    # 3. LCSq (cadenas de longitud 12)
    s1_q, s2_q = "AGGTABGXTXAY", "GXTXAYBAGGTA"
    for nombre, fn, args in [
        ("Recursiva", lcsq_recursiva, (s1_q, s2_q, len(s1_q), len(s2_q))),
        ("Memoización", lcsq_memo, (s1_q, s2_q, len(s1_q), len(s2_q))),
        ("Tabulación", lcsq_tabulacion, (s1_q, s2_q)),
    ]:
        res, t = medir(fn, *args)
        print(f"{'LCSq':<12} | {nombre:<14} | {res:<10} | {t:<12.4f}")

    # 4. LCS (cadenas de longitud 10)
    s1_s, s2_s = "ABABCABABC", "BABCABABCA"
    for nombre, fn, args in [
        ("Recursiva", lcs_recursiva, (s1_s, s2_s, len(s1_s), len(s2_s))),
        ("Memoización", lcs_memo, (s1_s, s2_s, len(s1_s), len(s2_s))),
        ("Tabulación", lcs_tabulacion, (s1_s, s2_s)),
    ]:
        res, t = medir(fn, *args)
        print(f"{'LCS':<12} | {nombre:<14} | {res:<10} | {t:<12.4f}")

if __name__ == "__main__":
    ejecutar_pruebas()