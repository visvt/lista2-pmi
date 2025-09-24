'''1. Crie um programa que valide um número de telefone brasileiro e formate-o
corretamente usando try/except'''

while True:
    try:
        num = int (input ("Digite o número de telefone (com DDD): "))
        num = str (num)
        if (len(num) == 11):
            break
        else:
            print ("Número inválido")
    except ValueError:
        print ("Informações inválidas, por gentileza digite novamente: ")
print (f"O número ({num[:2]}) {num[2:7]}-{num[7:11]} é válido.")
