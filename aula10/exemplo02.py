lst_venda = []
resposta = 's'
venda = 1
tentativas = 1

while resposta != 'n':
    try:
        valor = float(input('informe o valor: '))
    except ValueError:
        print('informe apenas numero !')
    except KeyboardInterrupt:
        print('ulsuario encerrou !')
        break
    else:
        lst_venda.append(valor)
        resposta = input('gostaria de continuar [s/n]?:'  )[0].lower()
        venda += 1
    finally:
        print(f'tentativa {tentativas}')
        tentativas += 1

print(f' finalisada ')

        