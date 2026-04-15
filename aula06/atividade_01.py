for u in range(10):
    print(f'\nAluno {u+1}')

    n1 = float(input('\nNota 1: '))
    n2 = float(input('Nota 2: '))
    n3 = float(input('Nota 3: '))
    n4 = float(input('Nota 4: '))
    
    media = (n1 + n2 + n3 + n4) / 4
    print(f'\nA média é {media}')

    if media >= 6:
        print('\nAprovado!')
    else:
        print('\nReprovado!')

