from typing import Callable

conditions: list[Callable[[int, int], int]] = []

left_rotator = "L"
right_rotator = "R"

dial_max_length: int = 100
           
def read_file(file_path: str) -> list[str]:
    try:
        with open(file_path, "r") as f:
            return f.readlines()

    except IOError:
        raise Exception(f"{file_path} is not a file")

def split_line(line: str) -> int:
    left_rotation: bool = left_rotator in line        

    line = line.split(f"{left_rotator}") if left_rotation else  line.split(f'{right_rotator}')    

    adder:int = int(line[1])
    if left_rotation:
        adder *= -1

    return adder

def zero_end_fn(number: int, adder: int) -> int:
    return 1 if (number + adder) % dial_max_length == 0 else 0

def zero_pass_fn(number: int, adder: int) -> int:
    result: int = 0
    zero_end = zero_end_fn(number, adder)

    add: int = 0
    while(adder != 0):
        number_is_zero: bool = number == 0
        if(adder < 0):
            add = max(adder, -dial_max_length)
            number += add

            if number_is_zero:
                result += 1 if add == -dial_max_length else 0
            else:
                result += 1 if number <= 0 else 0
        else:
            add = min(adder, dial_max_length)
            number += add

            if number_is_zero:
                result += 1 if add == dial_max_length else 0
            else:
                result += 1 if number >= dial_max_length else 0

        adder -= add
        number = number % dial_max_length
           
    result -= zero_end

    return result if result >=0 else 0


def first_problem() -> int:

    conditions.append(zero_end_fn)

    starting_number = 50
    result = 0
    input = read_file("./input.txt")
    for line in input:
        adder = split_line(line)

        for condition in conditions:
            result += condition(starting_number, adder)

        starting_number = (starting_number + adder) % dial_max_length

    return result

def second_problem() -> int:
   
    conditions.append(zero_end_fn)
    conditions.append(zero_pass_fn)

    starting_number = 50
    result = 0
    input = read_file("./input.txt")
    for line in input:
        adder = split_line(line)

        for condition in conditions:
            result += condition(starting_number, adder)

        starting_number = (starting_number + adder) % dial_max_length

    return result

def main():
    global conditions
    print(first_problem())
    conditions = []
    print(second_problem())

main()