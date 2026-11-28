# 1. Recursividad ingenua
def lcs_recursiva(s1, s2, m, n, cuenta=0):
    if m == 0 or n == 0:
        return cuenta
    
    nueva_cuenta = cuenta
    if s1[m - 1] == s2[n - 1]:
        nueva_cuenta = lcs_recursiva(s1, s2, m - 1, n - 1, cuenta + 1)
        
    return max(
        nueva_cuenta,
        lcs_recursiva(s1, s2, m - 1, n, 0),
        lcs_recursiva(s1, s2, m, n - 1, 0)
    )


# 2. Memoización (Top-Down)
def lcs_memo(s1, s2, m, n, cuenta=0, memo=None):
    if memo is None:
        memo = {}
    if m == 0 or n == 0:
        return cuenta
    if (m, n, cuenta) in memo:
        return memo[(m, n, cuenta)]
    
    nueva_cuenta = cuenta
    if s1[m - 1] == s2[n - 1]:
        nueva_cuenta = lcs_memo(s1, s2, m - 1, n - 1, cuenta + 1, memo)
        
    resultado = max(
        nueva_cuenta,
        lcs_memo(s1, s2, m - 1, n, 0, memo),
        lcs_memo(s1, s2, m, n - 1, 0, memo)
    )
    memo[(m, n, cuenta)] = resultado
    return resultado


# 3. Tabulación (Bottom-Up)
def lcs_tabulacion(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    max_longitud = 0
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
                max_longitud = max(max_longitud, dp[i][j])
            else:
                dp[i][j] = 0
                
    return max_longitud

# Ejemplo de uso
s1, s2 = "ABABC", "BABCA"
print("LCS:", lcs_recursiva(s1, s2, len(s1), len(s2)),
      lcs_memo(s1, s2, len(s1), len(s2)),
      lcs_tabulacion(s1, s2))  # Salida: 4 4 4 ("BABC")