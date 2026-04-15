resposta = "S"
soma = 0

while resposta !='N':
    venda = float(input('\nInforme o valor da venda: '))
    if venda > 1000:
        desconto = venda * 0.10
        nova_venda = venda - desconto
        print(f'O valor da venda foi de: {venda}')
        print(f'O valor do desconto foi de: {desconto}')
        print(f'O valo da venda com desconto foi de: {nova_venda}')
    else:
        print(f'Você não recebeu desconto, o valor da venda foi de: {venda}')

    resposta = input('\nQuer contiuar? [S/N]').upper().strip()[0]

