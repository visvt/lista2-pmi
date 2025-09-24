'''3. Implemente um conversor de bases numéricas (decimal, binário, octal, hexadecimal)
com validação.'''

num = str (input ("Insira o número decimal: "))
deci1 = int (num)
try:
    while True:
        dec = int (input (f"Você gostaria de converter o valor {num} em: 1-binário, 2-octal ou 3-hexadecimal?: "))
        if (dec == 1):
            if (deci1 == 0):
                print ("Resultado é 0")
            else:
                bina = ""
                tempo = deci1
                while tempo > 0:
                    resto = tempo % 2
                    bina = str (resto) + bina
                    tempo = tempo // 2
            print (f"{deci1} é = a {bina} binario")
            break
        elif (dec == 2):
            if (deci1 == 0):
                print ("Resultado é 0")
            else:
                octal = ""
                tempo = deci1
                while tempo > 0:
                    resto = tempo % 8
                    octal = str (resto) + octal
                    tempo = tempo // 8
            print (f"{deci1} é = a {octal} octal")
            break
        elif (dec == 3):
            if (deci1 == 0):
                print ("Resultado é 0")
            else:
                hexa = ""
                tempo = deci1
                while tempo > 0:
                    resto = tempo % 16
                    if (resto < 10):
                        hexa = str (resto) + hexa
                    elif (resto == 10):
                        hexa = "A" + hexa
                    elif (resto == 11):
                        hexa = "B" + hexa
                    elif (resto == 12):
                        hexa = "C" + hexa
                    elif (resto == 13):
                        hexa = "D" + hexa
                    elif (resto == 14):
                        hexa = "E" + hexa
                    elif (resto == 15):
                        hexa = "F" + hexa
                    tempo = tempo // 16
            print (f"{deci1} é = a {hexa} hexadecimal")
            break
        else:
            print ("Decisão de conversão inválida, escolha novamente")

except ValueError:
    print (f"{num} não é um decimal")