import os
from math import gcd, isqrt

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419, 421, 431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499, 503, 509, 521, 523, 541, 547, 557, 563, 569, 571, 577, 587, 593, 599, 601, 607, 613, 617, 619, 631, 641, 643, 647, 653, 659, 661, 673, 677, 683, 691, 701, 709, 719, 727, 733, 739, 743, 751, 757, 761, 769, 773, 787, 797, 809, 811, 821, 823, 827, 829, 839, 853, 857, 859, 863, 877, 881, 883, 887, 907, 911, 919, 929, 937, 941, 947, 953, 967, 971, 977, 983, 991, 997)
PRIMORIAL = 0xbe0f0c31d0243c3e18b15e7eb8fd4a97f3ae4a5a61753efe596658ed204dbc89152cce4f6d45ff31e75e47af0d9ee0769cc2359ed51b3d07670fa3841bfb1ab25c81a32286bc76a00d1099cda6579441ac501c02fc26f0af5f8cc3be08a0bf94463ca1907448cce8674a9e295c0ae0e69e87c82733ac3152cbb92ef1bcbd031323b19855bf71377f659746fb77fab5061f6f26bf8cac3eb81bfac313af73f48414820594f2bbfa1772ed42696
# lcm(1..5000), the Pollard p-1 stage exponent
P_MINUS_1_EXP = 0x5c849d3f7b1301f3e296b1bb6a844d60f114eee385099da9af2d61e32d75c44a920d599cdc08aad7a1481607f536e2ab1014f359f5199795da3274e43417f5b4c1984d9103f3d09a67cc314cfab8a1e75638abf100798891aa51e5fe72ee6ed5edb88c342a4bf95c71664c03b3fcdca6f420f08e17d1faa77c86a0ee4f07e04beb764ccf291e4bc12f750fc16f2c3b61697548e3747c415ed48288eea44518360daa8728baaf1d83137e2f65aa395cd85d8297e10cfdaea779b900717f420277b23874b6beb69d5d505ff66674237b5f9915d9cc3af0f2b442adad1cd3eb6a9e6168b505308634ce72f7b45fc2ca72735ac6a4ef800a267df69f0b3c4320cfc4587114f2f5883d63727ab6710cd0316c16ceef4f95a13647c64f0415ef49c285b6186334ba8e93ea60006e3acf340a7ad63fdc0dfb47a8e85ccfb5995e96cdc74337e71196d3fd2b684a97db6a9ea4c400259b3c8a4e8e2fd673487755e71671f861a806c610a9bce94aa01cbc474823d0466bf54dd3d65a98015e56365c90358c3900dde06b61f6d4a44d3b50805f2be8b43baa4106388415e2da65ff9efab77c44e0ef6abec7cefcba297e46128c0247c0497c6152b8ac300293693d1e9a10b0491362eb4e4b88a031aff1c7d20d31e600186d99760d4d918fd754a93db2a465bbb52a3f9dd4c3d3a73e4279845ac34e11e45472abb868c80f14191a9ab4cde8b828ecb53659e300db665887fa40675d5ec26907bd56b9261efaf43b31a19e279eb57b03a9e8f4b328f1ca697554b0d38dc8c7125265e28ffbdff7c5f12653dc30a1ab8da7933590a19b916a4a5d7617cb200aad1785d338b15de6dc4c58a776545ced8162da674760dcdda408c08b8d0a2a54ffff2c2da6701165763849d39ea4b9c38d119fe876896e04646977dc45921f8606f69ae957b6e431b04953b93c802c1937cb514e3cd3670e7ba4fa2ed700edf413359846cb59bee237b1abbbf8fd6b190a840f3b9ee1d3f1ccf8a2facfe9e1e0774e02425a85d39b85b42ad6d5100e9fd8da3f3f79973e1e5a2c542a863f23f15428da17d92cf4bb5826e7859f7e4780c7c221b645ed522428c914ad5c94888d856b8dc6c0bc95aa8cf07cff16a0720458bec5d40ec93d2af8b480f02e9c30e7a2eca80f54d46d863bbcf64e2097391f8950528a43cbf93520a5ae9a0a9aa6bf0640b1db147f5414f13e30120f6a18a5fc7ccfeded6e95301d31e500ef5ad5cf66f4fb70548ccac5537a7b2474ea38bf000


def is_prime(m):
    d = m - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    if m < 25326001:
        bases = (2, 3, 5)
    elif m < 3215031751:
        bases = (2, 3, 5, 7)
    elif m < 2152302898747:
        bases = (2, 3, 5, 7, 11)
    elif m < 3474749660383:
        bases = (2, 3, 5, 7, 11, 13)
    else:
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
        if a >= m:
            a %= m
            if a == 0:
                continue
        x = pow(a, d, m)
        if x == 1 or x == m - 1:
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def rho(n):
    c = 12345
    tried_p_minus_1 = False
    while True:
        y = 2
        r = 1
        g = 1
        while g == 1:
            if r >= 8192 and not tried_p_minus_1:
                tried_p_minus_1 = True
                g = gcd(pow(2, P_MINUS_1_EXP, n) - 1, n)
                if 1 < g < n:
                    return g
                g = 1
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                if r - k >= 64:
                    for _ in range(16):
                        y = (y * y + c) % n
                        q *= x - y
                        y = (y * y + c) % n
                        q *= x - y
                        y = (y * y + c) % n
                        q *= x - y
                        y = (y * y + c) % n
                        q = q * (x - y) % n
                else:
                    for _ in range(r - k):
                        y = (y * y + c) % n
                        q = q * (x - y) % n
                g = gcd(q, n)
                k += 64
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n):
    out = []
    m = n
    g = gcd(m, PRIMORIAL)
    if g > 1:
        for p in PRIMES:
            if g % p == 0:
                while m % p == 0:
                    out.append(p)
                    m //= p
                while g % p == 0:
                    g //= p
                if g == 1:
                    break
    stack = [m] if m > 1 else []
    while stack:
        m = stack.pop()
        if m < 1018081:
            out.append(m)
            continue
        if is_prime(m):
            out.append(m)
            continue
        r = isqrt(m)
        if r * r == m:
            stack.append(r)
            stack.append(r)
            continue
        # Fermat one step: catches two primes very close together
        a = r + 1
        t = a * a - m
        r = isqrt(t)
        if r * r == t and a - r > 1:
            stack.append(a - r)
            stack.append(a + r)
            continue
        # perfect cube check (prime cubes are common in the mix)
        r = round(m ** (1 / 3))
        for cand in (r - 1, r, r + 1):
            if cand > 1 and cand * cand * cand == m:
                stack.append(cand)
                stack.append(cand * cand)
                break
        else:
            d = rho(m)
            stack.append(d)
            stack.append(m // d)
    out.sort()
    return " ".join(map(str, out))


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outp = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(inp)[0]
    with open(os.path.join(inp, name), "rb") as f:
        data = f.read().split()
    nums = list(map(int, data[1:]))
    cache = {}
    lines = []
    for n in nums:
        line = cache.get(n)
        if line is None:
            line = factor(n)
            cache[n] = line
        lines.append(line)
    os.makedirs(outp, exist_ok=True)
    with open(os.path.join(outp, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(lines) + "\n")


main()
