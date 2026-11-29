import argparse
import hashlib
from pathlib import Path


LIMIT = 20
ORDINARY_SHA = '7c51098991748b96eb6479c856e2eef6b031077927a3d7681f522dce21d90e68'
DIAGONAL_SHA = '9e9e247cc7969e0e4b6c064a30120cda0c1f05731d4fdcf215a05de3a13f8c3d'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def multiply(left, right, degree):
    product = [0] * (degree + 1)
    for index, coefficient in enumerate(left):
        for offset in range(degree + 1 - index):
            product[index + offset] += coefficient * right[offset]
    return product


def compose(outer, inner, degree):
    result = [0] * (degree + 1)
    for coefficient in reversed(outer):
        result = multiply(result, inner, degree)
        result[0] += coefficient
    return result


def adjacent(series, degree, iteration=None):
    if iteration is None:
        iteration = degree
    previous = [0, 1] + [0] * (degree - 1)
    for _ in range(iteration - 1):
        previous = compose(series, previous, degree)
    return previous[degree], compose(series, previous, degree)[degree]


def table(path, digest):
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == digest, f'unexpected OEIS table bytes: {path.name}')
    pairs = [tuple(map(int, line.split())) for line in data.splitlines() if line.strip()]
    require([index for index, _ in pairs] == list(range(1, 257)), f'unexpected index range: {path.name}')
    return [value for _, value in pairs]


def power_of_two(index):
    return index > 0 and index & (index - 1) == 0


def check_iteration_table(ordinary):
    current = [0, 1] + [0] * (LIMIT - 1)
    for iteration in range(1, LIMIT + 1):
        current = compose(ordinary, current, LIMIT)
        for degree in range(1, LIMIT + 1):
            dyadic_index = degree.bit_length() - 1
            predicted_odd = power_of_two(degree) and (dyadic_index & (iteration - 1)) == 0
            require((current[degree] % 2 == 1) == predicted_odd,
                    f'iteration parity differs at m={iteration}, n={degree}')


def check_shifted_coefficients():
    for shift, expected in ((-1, [1, 1, -2, 12]), (1, [1, 1, -6, 80])):
        series = [0, 1, 1]
        for degree in (3, 4):
            series.append(0)
            previous, follow = adjacent(series, degree, degree + shift)
            series[degree] = previous - follow
            previous, follow = adjacent(series, degree, degree + shift)
            require(previous == follow, f'unequal shifted iterates at shift={shift}, n={degree}')
        require(series[1:] == expected, f'wrong integer prefix for shift={shift}')


def main():
    parser = argparse.ArgumentParser(description='Exact finite checks for OEIS A177775 and A395842.')
    parser.add_argument('oeis_tables', nargs='*', type=Path, metavar='TABLE')
    args = parser.parse_args()
    if len(args.oeis_tables) not in (0, 2):
        parser.error('give neither or both of b177775.txt and b395842.txt, in that order')

    ordinary = [0, 1, 1]
    diagonal = [1, 2]
    for degree in range(3, LIMIT + 1):
        ordinary.append(0)
        previous, follow = adjacent(ordinary, degree)
        ordinary[degree] = previous - follow
        previous, follow = adjacent(ordinary, degree)
        require(previous == follow, f'unequal adjacent iterates at n={degree}')
        diagonal.append(follow)

    require(all((value % 2 == 1) == power_of_two(index)
                for index, value in enumerate(ordinary[1:], 1)), 'ordinary parity check failed')
    require(diagonal[0] == 1 and all(value % 2 == 0 for value in diagonal[1:]), 'diagonal parity check failed')
    check_iteration_table(ordinary)
    check_shifted_coefficients()
    print('Integer recurrence: parity checked for both sequences at n=1..20; adjacent-iterate equality checked at n=3..20.')
    print('Iteration table: coefficient parity checked at all 400 pairs with 1 <= m,n <= 20.')
    print('Shifted constraints: fourth coefficients 12 (A177774) and 80 (A177776).')
    if args.oeis_tables:
        ordinary_table = table(args.oeis_tables[0], ORDINARY_SHA)
        diagonal_table = table(args.oeis_tables[1], DIAGONAL_SHA)
        require(ordinary[1:] == ordinary_table[:LIMIT], 'ordinary table prefix differs')
        require(diagonal == diagonal_table[:LIMIT], 'diagonal table prefix differs')
        require(all((value % 2 == 1) == power_of_two(index)
                    for index, value in enumerate(ordinary_table, 1)), 'ordinary table parity differs')
        require(diagonal_table[0] == 1 and all(value % 2 == 0 for value in diagonal_table[1:]), 'diagonal table parity differs')
        print('OEIS tables: exact agreement with the recurrence at n=1..20 and parity checked at n=1..256.')


if __name__ == '__main__':
    main()
