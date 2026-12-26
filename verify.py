# SPDX-License-Identifier: Apache-2.0
"""Three unit discs with an eclipse. Python 3.11 and python-flint 0.9.0."""
from flint import arb as A, ctx

ctx.prec = 128
CENTRES = ((-4, 0), (4, 0), (0, A(7) / 4))
N = 5
DEPTH = 40


def trace(offset, x=A(1), y=A(0), cap=N):
    """Return a certified prefix count and whether the category is decided."""
    last = None
    for j in range(cap + 1):
        choices = []
        for i, (cx, cy) in enumerate(CENTRES):
            if last == i:
                continue
            if last is None:
                along = cx * x + cy * y
            else:
                px, py = CENTRES[last]
                along = (cx - px) * x + (cy - py) * y
                if along < 0:
                    continue
            p = offset + cx * y - cy * x
            if abs(p) > 1:
                continue
            if not (abs(p) < 1 and (last is None or along > 0)):
                return j, False
            choices.append((along, i, p))
        if not choices:
            return j, True
        front = [item for item in choices if
                 all(item[1] == u[1] or item[0] < u[0] for u in choices)]
        if len(front) != 1:
            return j, False
        _, last, p = front[0]
        if j == cap:
            return cap + 1, True
        cx, cy = CENTRES[last]
        a = 2 * p * p - 1
        radicand = 1 - p * p
        if not (radicand > 0):
            return j + 1, False
        b = 2 * p * radicand.sqrt()
        x, y = a * x - b * y, b * x + a * y
        offset = p - cx * y + cy * x
    raise AssertionError("unreachable")


def one_hit_cartesian(lower, upper, bins):
    """Second test along the horizontal cut, using actual contact positions."""
    scale = 1 << 48
    lo = hi = 0
    # In increasing offset, the left and then the upper disc are visible.
    work = [(0, -scale, scale), (2, scale, 11 * scale // 4)]
    while work:
        disc, left, right = work.pop()
        offset = A(left + right, right - left) / (2 * scale)
        cx, cy = CENTRES[disc]
        ny = offset - cy
        z = 1 - ny * ny
        if z > 0:
            nx = -z.sqrt()
            qx, qy = cx + nx, offset
            vx, vy = 1 - 2*nx*nx, -2*nx*ny
            hit = ambiguous = False
            for i, (px, py) in enumerate(CENTRES):
                if i == disc:
                    continue
                x, y = px - qx, py - qy
                along = vx*x + vy*y
                gap = 1 - x*x - y*y + along*along
                if gap < 0 or along < 0:
                    continue
                if gap > 0 and along > 0:
                    hit = True
                else:
                    ambiguous = True
            if hit:
                continue
            if not ambiguous:
                lo += right - left
                hi += right - left
                continue
        if right - left > 1:
            mid = (left + right) // 2
            work.extend([(disc, left, mid), (disc, mid, right)])
        else:
            hi += right - left
    if not (15 * lower * scale <= 4 * bins * lo <= 4 * bins * hi <= 15 * upper * scale):
        raise ArithmeticError("one-hit cross-check")
    print("Cartesian one-hit width in units of 2^-48", lo, hi)


def horizontal():
    # The projected intervals cover exactly [-1, 11/4].
    # We count lengths in units of (15/4)/2**DEPTH.
    bins = 1 << DEPTH
    lower = [0] * (N + 2)
    upper = [0] * (N + 2)
    work = [(0, bins)]
    visits = 0
    unresolved = 0
    while work:
        i, k = work.pop()
        visits += 1
        offset = A(i + k, k - i) * 15 / (8 * bins) - 1
        n, decided = trace(offset)
        if decided:
            if n == 0:
                raise ArithmeticError("unexpected miss")
            lower[n] += k - i
            upper[n] += k - i
        elif k - i > 1:
            mid = (i + k) // 2
            work.extend([(i, mid), (mid, k)])
        else:
            unresolved += 1
            for j in range(max(n, 1), N + 2):
                upper[j] += 1
    if sum(lower) + unresolved != bins:
        raise ArithmeticError("lost intervals")
    print("depth, tested, unresolved", DEPTH, visits, unresolved)
    print("count, lower units, upper units, angular density enclosure")
    for j in range(1, N + 2):
        lo, hi = lower[j], upper[j]
        density = A(lo + hi, hi - lo) * 15 / (8 * bins * 24 * A.pi())
        print(j if j <= N else ">5", lo, hi, density.str(14))
    one_hit_cartesian(lower[1], upper[1], bins)


def aperture():
    bins, angles = 1 << 17, 1024
    lower = [0] * 4
    upper = [0] * 4
    visits = unresolved = 0
    for j in range(angles):
        angle = A(2*j + 1 - angles, 1) / (100 * angles)
        x, y = angle.cos(), angle.sin()
        work = [(0, bins)]
        while work:
            i, k = work.pop()
            visits += 1
            offset = 6 * A(i + k - bins, k - i) / bins
            n, decided = trace(offset, x, y, 2)
            if decided:
                lower[n] += k - i
                upper[n] += k - i
            elif k - i > 1:
                mid = (i + k) // 2
                work.extend([(i, mid), (mid, k)])
            else:
                unresolved += 1
                for m in range(n, 4):
                    upper[m] += 1
    if sum(lower) + unresolved != bins * angles:
        raise ArithmeticError("lost cells")
    unit = 1 / (100 * A.pi() * bins * angles)
    a = A(1)/100
    exact = (4*a + 7*a.sin()/2 + 8*(1-a.cos()))/(24*A.pi())
    if not (sum(lower[1:]) * unit < exact < sum(upper[1:]) * unit):
        raise ArithmeticError("projection consistency")
    print("aperture, tested, unresolved", visits, unresolved)
    print("count, lower cells, upper cells, probability enclosure")
    for j in range(1,4):
        lo, hi = lower[j], upper[j]
        probability = A(lo + hi, hi - lo) * unit / 2
        print(j if j <= 2 else ">2", lo, hi, probability.str(12))
    print("total with a hit", exact.str(14))


if __name__ == "__main__":
    horizontal()
    aperture()
