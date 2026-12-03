from itertools import pairwise
from pathlib import Path

import utils as u

with open(Path(__file__).parent / "input.txt", "r+") as file:
    raw_input = file.read()

ORDER = "roygbv"
INDEXES = {letter: index for index, letter in enumerate(ORDER)}
print(INDEXES)
R = 0
O = 1
Y = 2
G = 3
B = 4
V = 5

# part 1 -'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,_


def distance(cur: int, to: int):
    if cur < to:
        return to - cur
    return to - cur + 6


u.assert_equal(distance(0, 0), 6, "test de distance")
u.assert_equal(distance(0, 5), 5, "test de distance")
u.assert_equal(distance(5, 0), 1, "test de distance")


def part_1(program: str) -> int:
    """print("PROGRAM:", program)
    for cur, to in pairwise(f"r{program}"):
        print(cur, to)
        print(INDEXES[cur],INDEXES[to])
        print(distance(INDEXES[cur],INDEXES[to]))
        print("----")
    print("=========")"""
    return sum(
        distance(INDEXES[cur], INDEXES[to]) for cur, to in pairwise(f"r{program}")
    )


u.assert_equal(part_1("roygbv"), 11)
u.assert_equal(part_1("vbgyor"), 30)
u.assert_equal(part_1("vvvvvv"), 35)


u.answer_part_1(part_1(raw_input.strip()))

# part 2 -'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,_


def pimp_program(program: str):
    return "".join(instruction * program.count(instruction) for instruction in "rvbgyo")


u.assert_equal(pimp_program("rybryb"), "rrbbyy")


def part_2(program: str):
    return part_1(pimp_program(program))


u.assert_equal(part_2("vrvbvg"), 33)
u.assert_equal(part_2("groovyyoyo"), 55)
u.assert_equal(part_2("roygbvroygbvroygbv"), 103)

u.answer_part_2(part_2(raw_input.strip()))
