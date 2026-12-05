def sqrt(x, precision=12):
    guess = 0.0
    num_tries = 0
    epsillon = 0.0000000000000001

    for p in range(precision):
        while abs(guess**2 - x) >= epsillon:
            if guess**2 > x:
                guess -= 10**-p
                break
            guess += 10**-p
            num_tries += 1

    return guess, num_tries

        
print(sqrt(54321))
