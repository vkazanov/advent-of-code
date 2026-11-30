from hashlib import md5

i = 0
while True:
    i += 1

    h = md5(("iwrupvqb" + str(i)).encode()).hexdigest()
    if str(h).startswith("00000"):
        print(i)
        print(h)
        break

assert i == 346386
