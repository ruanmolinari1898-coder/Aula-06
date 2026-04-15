# Estrutura de Repetição (while)

# Número até 10

# i = 1
# while i <=10:
#     print(i)
#     i += 1

# Exemplo 02

# n = 1

# soma = 0
# while n != 0:
#     n = int(input('Digite um número: '))
#     soma += n

# print(f'\nO total foi: {soma}')

# Exemplo 03

resposta = "S"
soma = 0

while resposta !='N':
    n = int(input('Digite um número: '))
    soma += n 

    resposta = input('\nQuer contiuar? [S/N]').upper().strip()[0]

print(f'\nO total da soma é: {soma}')
