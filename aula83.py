
# _______________________
"""pessoa = {
    'nome': 'Cael',
    'sobrenome': 'Gomes',
}

(a1, a2) , b = pessoa.items()
print(a1, a2)   """            
#       
# ________________OU_______________________


"""pessoa = {
    'nome': 'Cael',
    'sobrenome': 'Gomes',
}
for chave, valor in pessoa.items():
    print(chave,valor)"""
#___________________________



"""
pessoa = {'nome': 'Cael',}
dados = {'idade': 16,}

pessoa_dados = {**pessoa, **dados}
print(pessoa_dados)"""

#_____OU_____

def mostro_argumentos(*args, **kwargs):
    for chave, valor in kwargs.items():
        print(chave, valor)
#mostro_argumentos(nome='Cael', idade=18)

# ou 

pessoa = {
    'nome': 'Cael',
    'sobrenome': 'Gomes',
    'idade': 18, 
    'altura': 1.73,
}
mostro_argumentos(**pessoa)