"""Verify the joint winding and tame height determinant for levels 971 and 1553."""

from collections import Counter
from functools import cache
from math import comb, gcd

from certificate import prime_trace
from modular_time_winding_certificate import LEVEL, MODEL, exact_symbols, path, winding

P = 97
LEFT = 971
RIGHT = 1553


def exponent_table(prime, generator):
    indices = {pow(generator, j, prime): j % P for j in range(prime - 1)}
    assert len(indices) == prime - 1 and (prime - 1) % (2 * P) == 0
    return indices


def symbol_value(a, modulus, symbols, inverses):
    """Evaluate the continued-fraction edges using just their bottom rows."""
    previous, current, orientation = 1, 0, -1
    value = 0
    while modulus:
        digit, remainder = divmod(a, modulus)
        following = (digit * current + previous) % LEVEL
        index = orientation * following * inverses[current] % LEVEL if current else LEVEL
        value += symbols[index]
        a, modulus = modulus, remainder
        previous, current, orientation = current, following, -orientation
    return value


def joint_winding(symbols, left_logs, right_logs):
    modulus = LEFT * RIGHT
    inverses = [0] + [pow(j, -1, LEVEL) for j in range(1, LEVEL)]
    matrix = [[0] * P for _ in range(P)]
    for a in range(1, modulus // 2 + 1):
        i, j = left_logs.get(a % LEFT), right_logs.get(a % RIGHT)
        if i is not None and j is not None:
            matrix[i][j] += symbol_value(a, modulus, symbols, inverses)
    for a in (1, 2, 350, LEFT, RIGHT, 18421, 519315):
        exact = sum(c * symbols[k] for k, c in path(a, modulus).items())
        assert exact == symbol_value(a, modulus, symbols, inverses)
    return matrix


def joint_coefficient(matrix, r, s):
    return sum(matrix[i][j] * comb(i, r) * comb(j, s)
               for i in range(r, P) for j in range(s, P))


def check_projections(matrix, symbols, left_logs, right_logs):
    for level, other, generator, shift, projection in (
        (LEFT, RIGHT, 6, left_logs[RIGHT % LEFT], [sum(row) for row in matrix]),
        (RIGHT, LEFT, 3, right_logs[LEFT % RIGHT], [sum(col) for col in zip(*matrix)]),
    ):
        base = winding(level, P, generator, symbols)
        trace = prime_trace(other, MODEL)
        assert projection == [trace * c - base[(j-shift) % P] - base[(j+shift) % P]
                              for j, c in enumerate(base)]


def check_slopes(matrix):
    orders = Counter()
    exceptional = {}
    for s, t in [(k, 1) for k in range(P)] + [(1, 0)]:
        coefficients = [0] * P
        for i, row in enumerate(matrix):
            for j, value in enumerate(row):
                coefficients[(s*i+t*j) % P] += value
        moments = tuple(sum(c * comb(k, r) for k, c in enumerate(coefficients) if k >= r)
                        for r in range(5))
        order = next(r for r, m in enumerate(moments) if m % P)
        orders[order] += 1
        if order > 2:
            exceptional[s, t] = moments
    assert orders == {2: 96, 4: 2}
    assert exceptional == {
        (59, 1): (0, -50343, -2370583, -73973558, -1714962233),
        (64, 1): (0, 190993, 12735809, 412428480, 9086464812),
    }
    return exceptional


def division_coordinates(n, x, y):
    """Signed primitive coordinates for n*(x,y) on the minimal model."""
    psi2 = 2*y + 1
    assert abs(psi2) == 1
    psi3 = 3*x**4 + 4*x**3 - 12*x*x + 3*x - 3
    psi4 = psi2 * (2*x**6 + 4*x**5 - 20*x**4 + 10*x**3 - 30*x*x - 8*x + 11)
    initial = (0, 1, psi2, psi3, psi4)

    @cache
    def psi(k):
        if k <= 4:
            return initial[k]
        j = k // 2
        if k % 2:
            return psi(j+2)*psi(j)**3 - psi(j-1)*psi(j+1)**3
        return psi(j)*psi2*(psi(j+2)*psi(j-1)**2 - psi(j-2)*psi(j+1)**2)

    d = psi(n)
    a = x*d*d - psi(n+1)*psi(n-1)
    twice_b = psi2*(psi(n+2)*psi(n-1)**2 - psi(n-2)*psi(n+1)**2) - d**3
    assert twice_b % 2 == 0
    b = twice_b // 2
    assert gcd(a, d) == gcd(b, d) == 1
    assert b*b+b*d**3 == a**3+a*a*d*d-2*a*d**4
    return a, b, d


def tame_pairing(level, logarithms, expected_units):
    count = level + 1 - prime_trace(level, MODEL)
    units = []
    for x, y in ((0, 0), (1, 0), (-2, -1)):
        a, b, d = division_coordinates(count, x, y)
        assert d % level == 0
        units.append(-a * pow(b, -1, level) % level)
    assert tuple(units) == expected_units
    hp, hq, hpq = (logarithms[u] * pow(count**2, -1, P) % P for u in units)
    return count, (-2*hp % P, (hp+hq-hpq) % P, -2*hq % P)


def main():
    symbols = exact_symbols()
    left_logs, right_logs = exponent_table(LEFT, 6), exponent_table(RIGHT, 3)
    joint = joint_winding(symbols, left_logs, right_logs)
    check_projections(joint, symbols, left_logs, right_logs)
    constant_and_linear = tuple(joint_coefficient(joint, r, s) for r, s in ((0, 0), (1, 0), (0, 1)))
    assert constant_and_linear == (0, -3298, -679) and all(c % P == 0 for c in constant_and_linear)
    quadratic = tuple(joint_coefficient(joint, r, s) for r, s in ((2, 0), (1, 1), (0, 2)))
    assert quadratic == (-106200, 944875, -38226)
    slopes = check_slopes(joint)

    n_left, left = tame_pairing(LEFT, left_logs, (53, 365, 905))
    n_right, right = tame_pairing(RIGHT, right_logs, (904, 1146, 1321))
    assert (n_left, n_right) == (967, 1590)
    assert left == (43, 10, 38) and right == (89, 84, 48)
    a, b, c = left
    d, e, f = right
    determinant = ((a*c-b*b) % P, (a*f+d*c-2*b*e) % P, (d*f-e*e) % P)
    assert determinant == (79, 80, 29)
    assert tuple(n_left*n_right*u % P for u in determinant) == tuple(c % P for c in quadratic)
    assert (-n_left*determinant[0] % P, -n_right*determinant[2] % P) == (43, 62)
    print(f"Joint winding quadratic: {tuple(c % P for c in quadratic)}")
    print(f"Tame height determinant: {determinant}, scaling factor {n_left*n_right % P}")
    print(f"Exceptional slopes of valuation four: {tuple(slopes)}")


if __name__ == "__main__":
    main()
