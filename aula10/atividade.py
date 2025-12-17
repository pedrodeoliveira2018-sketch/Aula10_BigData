def some (a,b,c):
    total= a + b / c
    # return total
for num in range(2):
    try:
        a = float(input('digite o primeiro numero: '))
        b = float(input('digite o segundo numero: '))
        c = float(input('digite o terceiro  numero: '))
        total= a + b / c
    except ValueError:
        print('erro digite apena numero ')
    except ZeroDivisionError:
        print('a conta  nao pode ser Zero ')    
    else:
        print(f'o resultado do calculo {total}')
       
        resposta = input('gostaria de continuar [s/n]?:'  )[0].lower()
