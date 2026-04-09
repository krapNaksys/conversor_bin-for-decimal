#Desafio é para fazer um conversor de numero Binario para decimal sem utilizar listas
#(Apenas um trabalho para treinar e demonstrar competencias tecnicas)

def inverso(binario): # funcao para inverter o numero binario pra o calculo começar da direita para esquerda
    inverso = binario[::-1]
    return inverso

def detectar(binario): # funcao para detectar valores diferentes de 1 e 0 e se detectar vai barrar e finalizar 
    for x in binario:  
        if x != "0" and x != "1":
            print(f"caracter: {x} não aceitavel, Apenas numero binarios sao aceitos")
            return False
    return True

def limite(binario): #funcao que lê o tamanho do input e define o limite de 8 caracteres
    quantidade = len(binario)
    if quantidade > 8:
        print("somente é valido numeros binarios de até 8 digitos")
        return False
    else:
        return True

def resultado(temporario): #funcao para converter o numero binario pra decimal
    contador = 0
    decimal = 0
    for x in temporario:#nessa funcao faz o calculo do digito binario multiplicado por 2 expoente ao indice
        decimal += (int(x) * 2 ** contador) #E soma todos na variavel resulta e o retorna o resultado
        contador += 1
    return decimal
#codigo que vai pedr o numero binario, pega o que retornou das funções e exibe para o usuario

binario = input("Insira seu numero binario: ")
limitado = limite(binario) #chama a funcao pra definir o limite
operacao = detectar(binario) #chama a funcao pra detectar caracters nao permitidos 
if operacao and limitado:
    temporario = inverso(binario) #chama a funcao e o que retorna vai para variavel
    decimal = resultado(temporario) #E a variavel vai dentro do parametro de outra funcao, E esse funcao retorna o resultado
    print(f"Seu numero Binario em Decimal é: {decimal}")
#Dificuldade 9/20