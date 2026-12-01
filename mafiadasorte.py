import random

# Variavél que recebe uma lista vazia para guardar o historico.
historico = []

#Cria uma lista com os numeros  de 1 a 75
disponiveis = list(range(1, 76))

#repete o sorteio enquanto houver numeros disponiveis
while disponiveis:
    
    #Aguarda o usuario  apertar ENTER ou digitar "sair"
    comando = input("\nPressione ENTER para sortear (ou digite 'sair'): ").strip().lower()
   
    #Encerra o programa se o usuario digitar "sair"
    if comando == "sair":
        break

# Sorteia um número aleatorio e remove dos siponiveis
    numero = random.choice(disponiveis)
    disponiveis.remove(numero)

# Salva o numero sorteado no historico
    historico.append(numero)

# Exibe o resultado atual, o historico e o historico ordenado
    print(f"\nNúmeros sorteados: {numero}")
    print(f"Histórico (ordem do sorteio): {historico}")
    print(f"Histórico (em ordem crescente): {sorted(historico)}")
