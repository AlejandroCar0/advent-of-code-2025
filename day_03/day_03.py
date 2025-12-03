def read_file(file_path: str) -> list[str]:
    with open("./data.txt", "r")as f:
        return f.readlines()


def max_joltage(data: str) -> int:
    line_length: int = len(data)

    if (line_length == 0):
        return 0

    max_first_digit: int = 0
    max_first_digit_index = line_length - 2

    max_second_digit: int = 0

    i = line_length-2
    while(i >= 0):
        digit: int = int(data[i])
        if (digit >= max_first_digit):
            max_first_digit = digit
            max_first_digit_index = i
        i -= 1
    i = line_length - 1
    while(i > max_first_digit_index):
        digit: int = int(data[i])
        if (digit >= max_second_digit):
            max_second_digit = digit
        i -= 1

    return (max_first_digit * 10) + max_second_digit

def max_element(data:str):
    line_length = len(data)
    max_digit = 0
    max_digit_index = 0

    for i in range(line_length):
        digit = int(data[i])
        if (digit > max_digit):
            max_digit = digit
            max_digit_index = i

    return max_digit_index

def max_joltage_2(data:str) -> int:
    result = 0
    i = 1
    while(i <= 12):
        if i < 12:
            max_digit_index = max_element(data[:-12 + i])
        else:
            max_digit_index = max_element(data)
           
        max_digit = int(data[max_digit_index])
        result += max_digit * (10 ** (12 - i))
        data = data[max_digit_index+1:]

        i += 1

    print(result)
    return result

data = read_file("./data.txt")

result = 0
result2 = 0
for line in data:
    line = line.strip("\n")
    result  += max_joltage(line)
    result2 += max_joltage_2(line)

print(f"mierdon: {result}")
print(f"mierdon2: {result2}")