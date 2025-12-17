def c_a (v ,n):
    r = v /n
    return r

for num in range (1, 4): 
    try:
        venda = float(input('informe o valor da venda: '))
        meta = float(input('informe a meta : '))
        resultato = c_a (venda , meta)
        # print(f'resultado : {resultato}')
    except ValueError:
        print('erro digite apena numero ')
    except ZeroDivisionError:
        print('a meta nao pode ser Zero ')
    else:
        print(f'resultado :{resultato}')
    finally : 
        print('peração finalizada !')