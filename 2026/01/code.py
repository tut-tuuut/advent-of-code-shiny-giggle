import operator
from functools import reduce
from pathlib import Path

import utils as u

with open(Path(__file__).parent / "input.txt", "r+") as file:
    raw_input = file.read()

# part 1 -'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,_


def find_most_frequent_ids_in_list(rows, nb_of_inputs=3) -> list:
    # extract distinct ids by parsing the list into a set:
    distinct_ids = set(rows)
    values_by_row = {id: 0 for id in distinct_ids}
    for row in rows:
        values_by_row[row] = values_by_row[row] + 1
    values_by_count_decreasing = [
        int(val) for val in sorted(values_by_row, key=values_by_row.get, reverse=True)
    ]
    return values_by_count_decreasing[:nb_of_inputs]


def product(l: list) -> int:
    return reduce(operator.mul, l)


example_1 = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

u.assert_equal(
    product(find_most_frequent_ids_in_list(example_1.splitlines())),
    186276,
    "test exemple 1",
)

u.answer_part_1(product(find_most_frequent_ids_in_list(raw_input.splitlines())))

# part 2 -'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,_


def find_least_frequent_ids_in_list(rows, nb_of_inputs=3) -> list:
    # extract distinct ids by parsing the list into a set:
    distinct_ids = set(rows)
    values_by_row = {id: 0 for id in distinct_ids}
    for row in rows:
        values_by_row[row] = values_by_row[row] + 1
    values_by_count_increasing = [
        int(val) for val in sorted(values_by_row, key=values_by_row.get)
    ]
    return values_by_count_increasing[:nb_of_inputs]


u.assert_equal(
    product(find_least_frequent_ids_in_list(example_1.splitlines())),
    193050,
    "test exemple 2",
)
u.answer_part_2(product(find_least_frequent_ids_in_list(raw_input.splitlines())))
