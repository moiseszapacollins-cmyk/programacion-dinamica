# 1. Recursividad ingenua
def cambio_recursivo(monedas, monto):
    if monto == 0:
        return 0
    if monto < 0:
        return float('inf')
    
    min_monedas = float('inf')
    for moneda in monedas:
        res = cambio_recursivo(monedas, monto - moneda)
        min_monedas = min(min_monedas, res + 1)
    return min_monedas


# 2. Memoización (Top-Down)
def cambio_memo(monedas, monto, memo=None):
    if memo is None:
        memo = {}
    if monto == 0:
        return 0
    if monto < 0:
        return float('inf')
    if monto in memo:
        return memo[monto]
    
    min_monedas = float('inf')
    for moneda in monedas:
        res = cambio_memo(monedas, monto - moneda, memo)
        min_monedas = min(min_monedas, res + 1)
        
    memo[monto] = min_monedas
    return min_monedas


# 3. Tabulación (Bottom-Up)
def cambio_tabulacion(monedas, monto):
    dp = [float('inf')] * (monto + 1)
    dp[0] = 0
    
    for i in range(1, monto + 1):
        for moneda in monedas:
            if i - moneda >= 0:
                dp[i] = min(dp[i], dp[i - moneda] + 1)
                
    return dp[monto]

# Ejemplo de uso
monedas = [1, 3, 4]
monto = 6
print("Cambio:", cambio_recursivo(monedas, monto),
      cambio_memo(monedas, monto),
      cambio_tabulacion(monedas, monto))  # Salida: 2 2 2 (3 + 3)