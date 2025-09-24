'''8. Desenvolva um sistema de cadastro de pessoas com validação de dados e busca.'''

cadastro = []
while True:
    decis = (input("Escolha o que gostaria de fazer \n 1 - Cadastrar \n 2 - Buscar \n"))
    if (decis == "1"):
        while True:
            try:
                print ("Cadastro de pessoas")
                nome = (input ("Insira o nome: "))
                idade = int (input ("Insira a idade: "))
                break
            except ValueError:
                print ("Dados inválidos, por favor digite novamente")
        pessoa = [[nome, idade]]
        cadastro = cadastro + [pessoa]
    elif (decis == "2"):
        try:
            print (f"Lista de cadastro  \n {cadastro} \n")
            ler = int (input ("Digite o número da pessoa que você busca: "))
            print (cadastro[ler])
        except IndexError:
            print ("Pessoa não cadastrada")