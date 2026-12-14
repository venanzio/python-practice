import operator

def sums(numbers):
    result = []
    total = 0

    for number in numbers:
        total += number
        result.append(total)

    return result

def int_char(code):
    return chr(operator.mod(code,94)+33)

def encode(in_str):
    in_codes = list(map(ord,in_str))
    out_codes = sums(in_codes)
    out_list = list(map(int_char,out_codes))
    return "".join(out_list)

in_pwd = input("clear password: ")
print("secret password: "+encode(in_pwd))
