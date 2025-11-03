import random
def int_to_binary_and_check_position(n):
    b = bin(n)[2:]
    pos = random.randint(0, len(b)-1)
    print(f"Binary: {b}")
    print(f"Random position: {pos}, Bit: {b[pos]}")
    print(b[pos] == '1')
