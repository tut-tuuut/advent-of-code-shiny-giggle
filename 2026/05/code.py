from pathlib import Path

import utils as u

with open(Path(__file__).parent / "input.txt", "r+") as file:
    raw_input = file.read()

# part 1 -'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,_

def shortest_instruction_possible(barcode:str):
    barcode = barcode.strip()
    if len(barcode.strip().replace("?", "")) < 2:
        return 1
    if len(set(barcode.strip().replace("?", ""))) == 1:
        return 1
    for step in range(2, len(barcode)): # check every candidate length (step)
        for y in range(step):
            values = set(barcode[z] for z in range(y,len(barcode), step))
            values.discard("?")
            if len(values) > 1:
                break
        else:
            return step
    return len(barcode)

u.assert_equal(shortest_instruction_possible("??????"), 1)           
u.assert_equal(shortest_instruction_possible("???c??"), 1)           
u.assert_equal(shortest_instruction_possible("c??c??"), 1)           
u.assert_equal(shortest_instruction_possible("abcabcabc"), 3)

u.assert_equal(shortest_instruction_possible("?rv"), 2)
u.assert_equal(shortest_instruction_possible("o??v???y"), 5)
u.assert_equal(shortest_instruction_possible("??bg?v??"), 4)

u.assert_equal(shortest_instruction_possible("anticonstitutionnel"), 19)
u.assert_equal(shortest_instruction_possible("anticonstitutionnelant"), 19)

u.answer_part_1(sum(shortest_instruction_possible(barcode) for barcode in raw_input.splitlines()))

# part 2 -'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,__,.-'*'-.,_

u.answer_part_2(shortest_instruction_possible("".join(raw_input.splitlines())))