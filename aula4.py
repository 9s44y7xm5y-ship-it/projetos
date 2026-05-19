primeiro_valor = input('Digite o primeriro valor: ')
segundo_valor = input('Digite outro valor ')
if primeiro_valor >segundo_valor:
    print(
        f'{primeiro_valor} e maior que {segundo_valor}')
elif primeiro_valor < segundo_valor:
    print(
        f'{segundo_valor} e maior que {primeiro_valor}'
    )
else:
    print('Os vslores sao iguais')
    