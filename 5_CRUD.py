'''5. Desenvolva um sistema de controle de estoque usando listas e tuplas com operações
CRUD [Create (Criar), Read (Ler), Update (Atualizar) e Delete (Apagar)]'''
estoque = []
print ("Bem-vindo(a) ao mercadinho da vila")
while True:
    decis = (input("Escolha o que gostaria de fazer \n 1 - Criar \n 2 - Ler \n 3 - Atualizar \n 4 - Deletar \n"))
    if (decis == "1"):
        while True:
            try:
                print ("Adicione um novo produto")
                nome = (input ("Insira o nome do produto: "))
                id = int (input ("Insira o ID do produto: "))
                qtd = int (input ("Insira a quantidade no estoque: "))
                valor = float (input ("Insira o valor do produto em R$: "))
                break
            except ValueError:
                print ("Dados inválidos, por favor digite novamente")
        produto = [(nome, id), [qtd, valor]]
        estoque = estoque + [produto]
    elif (decis == "2"):
        try:
            ler = int (input ("Digite o número do produto que você gostaria de ler: "))
            print (estoque[ler])
        except IndexError:
            print ("Produto não está no estoque")
    elif (decis == "3"):
        try:
            atu = int (input ("Digite o número do produto que você quer atualizar: "))
            nom = (input ("Insira o novo nome do produto: "))
            ide = int (input ("Insira o novo ID do produto: "))
            quant = int (input ("Digite a quantidade atualizada do estoque: "))
            val = float (input ("Digite o valor atualizado do produto: "))
            prod = [(nom, ide), [quant, val]]
            estoque[atu] = prod
        except IndexError:
            print ("Atualização não feita pois não existe esse produto no estoque")
    elif (decis == "4"):
        try:
            delet = int (input ("Digite o número do produto que vocÊ quer deletar: "))
            estoque[delet] = []
        except IndexError:
            print ("Produto não está no estoque")