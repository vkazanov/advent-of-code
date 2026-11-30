from hashlib import md5

i = 0
while True:
    i += 1


    h = md5(b"iwrupvqb" + str(i).encode()).hexdigest()
    if h.startswith("000000"):
        print(i)
        break

assert i == 9958218
