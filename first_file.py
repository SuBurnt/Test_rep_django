n = 0
while n <= 10:
    print(f'Hello man number', n)
    if n % 2 == 1:
        print(f'Person number', n, 'is excluded')
    else:
        print(f'A Person number', n, 'passed')
    n += 1    