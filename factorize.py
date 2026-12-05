def factorize(n):
    if n < 2: return []
    out = []
    for p in (2, 3, 5):
        while n % p == 0:
            out.append(p); n //= p
    d = 7
    inc = (4, 2, 4, 2, 4, 6, 2, 6)
    i = 0
    while d * d <= n:
        while n % d == 0:
            out.append(d); n //= d
        d += inc[i]; i = (i + 1) & 7
    if n > 1: out.append(n)
    return out
