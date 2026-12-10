import os

# Open cells ('.', 'S', 'E') -> 1, everything else ('#', '\n') -> 0.
TABLE = bytes(1 if c in b".SE" else 0 for c in range(256))


def solve(rows, r, c):
    # Flat grid, rows joined by '\n' (stride c + 1), plus a trailing '\n'
    # and a row of '#' padding. The padding makes every neighbour index of
    # every real cell land on a real cell, a '\n' or a '#', so no bounds
    # checks are needed (a negative index wraps into the '#' padding).
    raw = b"\n".join(rows) + b"\n" + b"#" * c
    s = raw.find(b"S")
    e = raw.find(b"E")
    g = bytearray(raw.translate(TABLE))
    w = c + 1
    q = [s]
    g[s] = 0
    head = 0
    d = 0
    ap = q.append
    while head < len(q):
        end = len(q)
        while head < end:
            i = q[head]
            head += 1
            if i == e:
                return d
            j = i - 1
            if g[j]:
                g[j] = 0
                ap(j)
            j = i + 1
            if g[j]:
                g[j] = 0
                ap(j)
            j = i - w
            if g[j]:
                g[j] = 0
                ap(j)
            j = i + w
            if g[j]:
                g[j] = 0
                ap(j)
        d += 1
    return -1


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for n in os.listdir(inp):
        if n.endswith(".in"):
            name = n
            break
    with open(os.path.join(inp, name), "rb") as f:
        toks = f.read().split()
    t = int(toks[0])
    k = 1
    res = []
    for _ in range(t):
        r = int(toks[k])
        c = int(toks[k + 1])
        k += 2
        rows = toks[k:k + r]
        k += r
        res.append(str(solve(rows, r, c)))
    with open(os.path.join(out, name[:-3] + ".out"), "wb") as f:
        f.write(("\n".join(res) + "\n").encode())


main()
