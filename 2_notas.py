'''2. Desenvolva um sistema de notas que calcule média, identifique aprovação/reprovação
e trate entradas inválidas.'''

while True:
    try:
        nota1 = float (input ("Insira a primeira nota: "))
        nota2 = float (input ("Insira a segunda nota: "))
        nota3 = float (input ("Insira a terceira nota: "))
        nota4 = float (input ("Insira a quarta nota: "))
        media = ((nota1 + nota2 + nota3 + nota4) / 4)
        break
    except ValueError:
        print ("Valor digitado não aceito")
if (media >= 7):
    print (f"Nota {media}; aluno aprovado!")
elif (5 <= media < 7):
    print (f"Nota {media}; aluno de recuração")
else:
    print (f"Nota {media}; aluno reprovado")