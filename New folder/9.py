def brute_force_otp(target):
    for i in range(10000):
        guess = f'{i:04d}'
        if guess == target:
            return guess, i+1
