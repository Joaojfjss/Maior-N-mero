def maior_numero(a, b, c):
    """Retorna o maior número entre três valores."""
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c


print(maior_numero(10, 20, 5))   
print(maior_numero(3, 3, 1))     