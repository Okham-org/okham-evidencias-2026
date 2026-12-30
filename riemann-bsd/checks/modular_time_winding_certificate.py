"""Reconstruct the conductor-389 Manin symbols and evaluate good-level winding."""

from collections import Counter
from math import comb, gcd, isqrt

from certificate import prime_trace
from gaussian_box_certificate import SCALE
from paper_v_base_change_certificate import LEVEL, MODEL, bareiss, cusp_values
from paper_v_denominator_certificate import full_real_period, pi_enclosure


def projective_index(c, d):
    return c * pow(d, -1, LEVEL) % LEVEL if d % LEVEL else LEVEL


def path(a, modulus):
    """Oriented modular-symbol edges from infinity to a/modulus."""
    coefficients = Counter()
    p0, q0, p1, q1 = 0, 1, 1, 0
    while modulus:
        digit, remainder = divmod(a, modulus)
        a, modulus = modulus, remainder
        p2, q2 = digit * p1 + p0, digit * q1 + q0
        determinant = p2 * q1 - p1 * q2
        assert abs(determinant) == 1
        coefficients[projective_index(q2, determinant * q1)] += 1
        p0, q0, p1, q1 = p1, q1, p2, q2
    return coefficients


def cusp_constraints():
    pi = pi_enclosure()
    inverse_half_period = full_real_period(pi).divide_integer(2).reciprocal()
    values, tail = cusp_values(pi)
    for a in range(1, LEVEL):
        other = -pow(a, -1, LEVEL) % LEVEL
        value = (values[a] - values[other] + tail) * inverse_half_period
        lower = -(-value.low // SCALE)
        assert lower == value.high // SCALE
        yield path(a, LEVEL), lower


def manin_constraints():
    for c, d in [(j, 1) for j in range(LEVEL)] + [(1, 0)]:
        first = projective_index(c, d)
        yield Counter((first, projective_index(d, -c))), 0
        yield Counter((first, projective_index(d, -c-d), projective_index(-c-d, c))), 0
        even = Counter({first: 1})
        even[projective_index(c, -d)] -= 1
        yield even, 0
    yield Counter({projective_index(0, -1): 1}), 0
    yield from cusp_constraints()


def solve_modulo(equations, prime):
    pivots = {}
    for entries, value in equations:
        row = {k: c % prime for k, c in entries.items() if c % prime}
        value %= prime
        while row:
            index = min(row)
            if index not in pivots:
                inverse = pow(row[index], -1, prime)
                pivots[index] = ({k: c * inverse % prime for k, c in row.items()}, value * inverse % prime)
                break
            factor = row[index]
            leading_row, leading_value = pivots[index]
            value = (value - factor * leading_value) % prime
            for key, coefficient in leading_row.items():
                updated = (row.get(key, 0) - factor * coefficient) % prime
                if updated:
                    row[key] = updated
                else:
                    row.pop(key, None)
        else:
            assert value == 0
    assert len(pivots) == LEVEL + 1
    solution = [0] * (LEVEL + 1)
    for index in reversed(range(LEVEL + 1)):
        row, value = pivots[index]
        solution[index] = (value - sum(c * solution[k] for k, c in row.items() if k != index)) % prime
    return [(s + prime // 2) % prime - prime // 2 for s in solution]


def exact_symbols():
    equations = list(manin_constraints())
    symbols = solve_modulo(equations, 97)
    assert all(sum(c * symbols[k] for k, c in row.items()) == value for row, value in equations)
    return symbols


def winding(modulus, degree, generator, symbols):
    logarithms = {pow(generator, j, modulus): j for j in range(modulus - 1)}
    assert len(logarithms) == modulus - 1 and (modulus - 1) % (2 * degree) == 0
    sums = [0] * degree
    for a, j in logarithms.items():
        sums[j % degree] += sum(c * symbols[k] for k, c in path(a, modulus).items())
    assert all(value % 2 == 0 for value in sums)
    return [value // 2 for value in sums]


def cyclotomic_norm(coefficients):
    degree = len(coefficients)
    matrix = [[coefficients[(i - j) % degree] - coefficients[(degree - 1 - j) % degree]
               for j in range(degree - 1)] for i in range(degree - 1)]
    return bareiss(matrix)


def main():
    cases = (
        (97, 971, 6, 5, (0, 97, 3147), 19497501293955326522097182875751),
        (97, 1553, 3, -36, (0, -194, -10317), 38265071327642315067668094009611451601490861),
        (97, 1747, 2, -56, (0, 0, 2490), 3800600208520783857847869639097409625985081),
        (389, 9337, 5, None, (0, 1167, 126470), None),
    )
    symbols = exact_symbols()
    multipliers = [187022866628199982766488387]
    for p, modulus, generator, trace, expected, multiplier in cases:
        assert all(modulus % q for q in range(2, isqrt(modulus) + 1))
        if trace is not None:
            assert prime_trace(modulus, MODEL) == trace
        coefficients = winding(modulus, p, generator, symbols)
        first = tuple(sum(c * comb(k, j) for k, c in enumerate(coefficients) if k >= j) for j in range(3))
        assert first == expected and first[0] == 0 and first[1] % p == 0 and first[2] % p
        if multiplier is not None:
            assert cyclotomic_norm(coefficients) == p**2 * multiplier**2
            assert all(gcd(other, multiplier) == 1 for other in multipliers)
            multipliers.append(multiplier)
        print(f"p={p}, conductor={modulus}, first coefficients={first}, quadratic residue={first[2] % p}")
    assert 13 * (5 - 2) + (-36 - 2) == 1
    assert pow(pow(112, -1, LEVEL), 3, LEVEL) == 25 and pow(25, 4, LEVEL) == 69


if __name__ == "__main__":
    main()
