for i in range(5):
    print(i)
    
a = ["Mary", "had", "a", "little", "lamb"]
for i in range(len(a)):
    print(i, a[i])
    
for n in range(2, 10):
    for x in range(2, n):
        if n % 2 == 0:
            print(f"{n} equals {x} * {n//x}")
            break
for num in range(2, 10):
    if num % 2 == 0:
        print(f"Found an even number {num}")
        continue
    print(f"Found an odd number {num}")