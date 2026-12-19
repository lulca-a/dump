import random

possibilidades = random.sample(range(0,100),100)
numero_escolhido = random.randint(0,100)

med_atual = sum(possibilidades) / len(possibilidades)

passo = 0

possibilidades.sort()
metade_cima = possibilidades[:round(len(possibilidades))]
metade_baixo = possibilidades[round(len(possibilidades)):]

while False:
    pass
else:
    print(f' O número foi encontrado \n{numero_escolhido=} \n{med_atual=} \n{passo=}')

print(f'{possibilidades=}')
print(f'{numero_escolhido=}')




''' 
#Essa é minha exit()tentativa em criar uma busca binária. 

##o pé criar um scirpt que lê arquivos em texto e faz a busca por numeros ou palavras no arquivo
##
'''
