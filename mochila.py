# 1. Recursividad ingenua
def mochila_recursiva(pesos, valores, capacidad, n):
    if n == 0 or capacidad == 0:
        return 0
    if pesos[n - 1] > capacidad:
        return mochila_recursiva(pesos, valores, capacidad, n - 1)
    
    incluir = valores[n - 1] + mochila_recursiva(pesos, valores, capacidad - pesos[n - 1], n - 1)
    excluir = mochila_recursiva(pesos, valores, capacidad, n - 1)
    return max(incluir, excluir)


# 2. Memoización (Top-Down)
def mochila_memo(pesos, valores, capacidad, n, memo=None):
    if memo is None:
        memo = {}
    if n == 0 or capacidad == 0:
        return 0
    if (n, capacidad) in memo:
        return memo[(n, capacidad)]
    
    if pesos[n - 1] > capacidad:
        resultado = mochila_memo(pesos, valores, capacidad, n - 1, memo)
    else:
        incluir = valores[n - 1] + mochila_memo(pesos, valores, capacidad - pesos[n - 1], n - 1, memo)
        excluir = mochila_memo(pesos, valores, capacidad, n - 1, memo)
        resultado = max(incluir, excluir)
        
    memo[(n, capacidad)] = resultado
    return resultado


# 3. Tabulación (Bottom-Up)
def mochila_tabulacion(pesos, valores, capacidad):
    n = len(valores)
    dp = [[0] * (capacidad + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(1, capacidad + 1):
            if pesos[i - 1] <= w:
                dp[i][w] = max(valores[i - 1] + dp[i - 1][w - pesos[i - 1]], dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]
                
    return dp[n][capacidad]

# Ejemplo de uso
pesos = [2, 3, 4, 5]
valores = [3, 4, 5, 6]
capacidad = 5
print("Mochila:", mochila_recursiva(pesos, valores, capacidad, len(valores)),
      mochila_memo(pesos, valores, capacidad, len(valores)),
      mochila_tabulacion(pesos, valores, capacidad))  # Salida: 7 7 7