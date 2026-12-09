"""Standalone verifier for the ideal four-wire 777 construction."""
import cmath
import itertools
import math

WIRES = (0, 3, 8, 9)
MASKS = (9, 257, 264, 513, 520, 768, 777)
REPRESENTATIVES = tuple(range(0, 16, 2))
TOL = 1e-12

def physical_mask(word):
    return sum(((word >> k) & 1) << q for k, q in enumerate(WIRES))

def signature(word):
    return tuple((physical_mask(word) & m).bit_count() % 2 for m in MASKS)

def signs(word):
    return tuple(1 - 2 * ((word >> k) & 1) for k in range(4))

def x_distribution(word, degrees):
    radians = tuple(math.radians(x) for x in degrees)
    p = sum(s * t for s, t in zip(signs(word), radians)) / 2
    a, b = cmath.exp(-1j*p), cmath.exp(1j*p)
    out = [0.0, 0.0]
    for x in range(16):
        u = (-1)**((x & word).bit_count())
        v = (-1)**((x & (word ^ 15)).bit_count())
        probability = abs((a*u + b*v)/(4*math.sqrt(2)))**2
        out[x.bit_count() % 2] += probability
    return tuple(out)

def check(yes, message):
    if not yes:
        raise AssertionError(message)

def close(a, b):
    return abs(a-b) < TOL

def run():
    groups = {}
    for w in range(16):
        groups.setdefault(signature(w), []).append(w)
    check(len(groups) == 8 and all(len(v)==2 and v[0]^v[1]==15 for v in groups.values()), "signature pairs")

    lines = sorted({tuple(sorted((a,b,a^b))) for a,b in itertools.combinations(MASKS,2)})
    check(len(lines)==7 and all(len(set(t))==3 and set(t)<=set(MASKS) for t in lines), "Fano lines")
    pair_counts = [sum(a in line and b in line for line in lines) for a,b in itertools.combinations(MASKS,2)]
    check(pair_counts == [1]*21, "unique line through each pair")

    for w in REPRESENTATIVES:
        for angles in [(0,0,0,0),(45,-15,0,0),(31,81,-42,108),(179,-72,15,12)]:
            phase = math.radians(sum(s*x for s,x in zip(signs(w),angles)))
            even, odd = x_distribution(w, angles)
            check(close(even+odd,1) and close(odd,math.sin(phase/2)**2), "explicit X-basis readout")

    path = [(60,0,0,0),(45,-15,0,0),(30,-30,0,0)]
    for t, expected in zip(path,(.25,(2-math.sqrt(3))/4,0.0)):
        check(close(x_distribution(0,t)[1],expected), "agreement path")
        check(close(x_distribution(2,t)[1],.25), "disagreement path")

    for a,b in itertools.product(range(-180,181,15), repeat=2):
        t = (a,0,-a,0)
        check(all(close(x_distribution(w,t)[1],0) for w in (0,2)), "shared dark line")
        t = (a,b,0,0)
        if a == b:
            check(close(x_distribution(2,t)[1],0), "disagreement symmetry")

    returns = []
    for flags in itertools.product((0,1),repeat=4):
        angle = tuple(180*i for i in flags)
        odd = sum(flags) % 2
        check(all(close(x_distribution(w,angle)[1],odd) for w in REPRESENTATIVES), "half-turn family")
        if not odd:
            returns.append(sum(f << wire for f,wire in zip(flags,WIRES)))
    check(sorted(returns)==[0,*MASKS], "shared returns match the Fano masks")
    print("Verified eight signature pairs, the worked path, eight shared returns, and seven Fano lines.")
    for line in lines:
        print(*line)

if __name__ == "__main__":
    run()
