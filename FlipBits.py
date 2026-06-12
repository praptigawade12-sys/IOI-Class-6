def flip_bits(a,b):
    flips = 0
    while a>0 or b>0:
        last_a = a & 1
        last_b = b & 1
        if last_a != last_b:
            flips += 1
        a = a>>1
        b = b>>1
    return flips

a = int(input("Enter value for a :"))
b = int(input("Enter value for b :"))

print(flip_bits(a,b))