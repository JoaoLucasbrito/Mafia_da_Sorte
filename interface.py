import tkinter as tk
from tkinter import messagebox
import random

# Lista com os números disponíveis para sorteio, de 1 até 75
disponiveis = list(range(1, 76))

# Lista que armazena os números que já foram sorteados
historico = []

# Definição das cores utilizadas na interface
AZUL = "#061B50"
AZUL_CLARO = "#102F75"
DOURADO = "#FFC000"
BRANCO = "#FFFFFF"
PRETO = "#111111"
VERDE = "#168A27"

# Criação da janela principal do programa
janela = tk.Tk()
janela.title("Máfia da Sorte - Bingo")
janela.geometry("1080x780")
janela.configure(bg=AZUL)
janela.resizable(True, True)

# Criação do cabeçalho do sistema
cabecalho = tk.Frame(janela, bg=AZUL, pady=15)
cabecalho.pack(fill="x")

# Título principal do bingo
tk.Label(
    cabecalho,
    text="🎩 MÁFIA DA SORTE 🍀",
    font=("Arial", 30, "bold"),
    fg=DOURADO,
    bg=AZUL
).pack()

# Subtítulo com informações do sorteio
tk.Label(
    cabecalho,
    text="BINGO DA SORTE • SORTEIO DE 1 A 75",
    font=("Arial", 12, "bold"),
    fg=BRANCO,
    bg=AZUL
).pack(pady=5)

# Linha dourada para decoração da interface
tk.Frame(janela, bg=DOURADO, height=3).pack(fill="x", padx=30, pady=5)

# Criação da área principal que contém os painéis
principal = tk.Frame(janela, bg=AZUL)
principal.pack(fill="both", expand=True, padx=25, pady=15)

# Criação do painel esquerdo, onde ficam o sorteio e os botões
painel_esquerdo = tk.Frame(principal, bg=AZUL_CLARO, padx=20, pady=20)
painel_esquerdo.pack(side="left", fill="both", expand=True, padx=10)

# Texto que identifica a área do número sorteado
tk.Label(
    painel_esquerdo,
    text="NÚMERO SORTEADO",
    font=("Arial", 16, "bold"),
    fg=DOURADO,
    bg=AZUL_CLARO
).pack(pady=10)

# Criação da bola que mostra o último número sorteado
bola = tk.Label(
    painel_esquerdo,
    text="--",
    font=("Arial", 65, "bold"),
    fg=PRETO,
    bg=BRANCO,
    width=3,
    height=1,
    relief="raised",
    bd=5
)
bola.pack(pady=15)

# Mensagem que informa o estado atual do sorteio
informacao = tk.Label(
    painel_esquerdo,
    text="Aguardando sorteio...",
    font=("Arial", 12),
    fg=BRANCO,
    bg=AZUL_CLARO
)
informacao.pack(pady=10)


# Função responsável por realizar o sorteio dos números
def sortear():

    # Verifica se ainda existem números disponíveis
    if not disponiveis:
        messagebox.showinfo("Bingo", "Todos os números já foram sorteados!")
        return

    # Escolhe aleatoriamente um número disponível
    numero = random.choice(disponiveis)

    # Remove o número sorteado da lista de disponíveis
    disponiveis.remove(numero)

    # Adiciona o número sorteado ao histórico
    historico.append(numero)

    # Atualiza a bola com o número sorteado
    bola.config(text=str(numero))

    # Atualiza a mensagem informativa
    informacao.config(text=f"Número {numero} sorteado!")

    # Adiciona o número ao início da lista de histórico
    lista_historico.insert(0, f"   Número: {numero}")

    # Atualiza a quantidade de números sorteados
    quantidade.config(text=f"Números sorteados: {len(historico)} / 75")

    # Altera a cor do número sorteado no painel
    botoes[numero].config(bg=DOURADO, fg=PRETO)

    # Exibe todos os números sorteados em ordem crescente
    crescente.config(text="Ordem crescente: " + str(sorted(historico)))


# Função responsável por reiniciar a partida
def reiniciar():

    # Pergunta ao usuário se deseja realmente reiniciar o bingo
    if not messagebox.askyesno("Reiniciar", "Deseja reiniciar o bingo?"):
        return

    # Limpa a lista de números disponíveis
    disponiveis.clear()

    # Adiciona novamente os números de 1 até 75
    disponiveis.extend(range(1, 76))

    # Limpa o histórico de números sorteados
    historico.clear()

    # Restaura a bola para o estado inicial
    bola.config(text="--")

    # Restaura a mensagem inicial
    informacao.config(text="Aguardando sorteio...")

    # Zera o contador de números sorteados
    quantidade.config(text="Números sorteados: 0 / 75")

    # Apaga todos os registros do histórico
    lista_historico.delete(0, tk.END)

    # Limpa a informação de ordem crescente
    crescente.config(text="Ordem crescente: []")

    # Percorre todos os números do painel
    for numero in range(1, 76):

        # Retorna a cor de todos os números para branco
        botoes[numero].config(bg=BRANCO, fg=PRETO)


# Criação do botão responsável por sortear os números
botao_sortear = tk.Button(
    painel_esquerdo,
    text="🎱  SORTEAR NÚMERO",
    font=("Arial", 16, "bold"),
    bg=DOURADO,
    fg=PRETO,
    activebackground="#E6A800",
    cursor="hand2",
    relief="raised",
    bd=4,
    command=sortear
)
botao_sortear.pack(fill="x", pady=(20, 10))

# Criação do botão para reiniciar a partida
botao_reiniciar = tk.Button(
    painel_esquerdo,
    text="🔄  REINICIAR PARTIDA",
    font=("Arial", 14, "bold"),
    bg=VERDE,
    fg=BRANCO,
    activebackground="#0F6B1D",
    activeforeground=BRANCO,
    cursor="hand2",
    relief="raised",
    bd=4,
    command=reiniciar
)
botao_reiniciar.pack(fill="x", pady=(0, 10))

# Texto que mostra a quantidade de números sorteados
quantidade = tk.Label(
    painel_esquerdo,
    text="Números sorteados: 0 / 75",
    font=("Arial", 12, "bold"),
    fg=DOURADO,
    bg=AZUL_CLARO
)
quantidade.pack(pady=5)

# Criação do painel direito, responsável pelo histórico
painel_direito = tk.Frame(principal, bg=AZUL_CLARO, padx=15, pady=15)
painel_direito.pack(side="right", fill="both", padx=10)

# Título da área de histórico
tk.Label(
    painel_direito,
    text="📋 HISTÓRICO",
    font=("Arial", 16, "bold"),
    fg=DOURADO,
    bg=AZUL_CLARO
).pack(pady=10)

# Lista visual que apresenta os números já sorteados
lista_historico = tk.Listbox(
    painel_direito,
    width=25,
    height=16,
    font=("Arial", 12, "bold"),
    bg=BRANCO,
    fg=PRETO,
    selectbackground=DOURADO
)
lista_historico.pack(pady=5)

# Texto que apresenta os números sorteados em ordem crescente
crescente = tk.Label(
    painel_direito,
    text="Ordem crescente: []",
    font=("Arial", 9),
    fg=BRANCO,
    bg=AZUL_CLARO,
    wraplength=230,
    justify="left"
)
crescente.pack(pady=10)

# Criação do painel inferior que contém os números de 1 até 75
painel_numeros = tk.Frame(janela, bg=AZUL, padx=20, pady=5)
painel_numeros.pack(fill="x")

# Título do painel de números
tk.Label(
    painel_numeros,
    text="PAINEL DE NÚMEROS",
    font=("Arial", 16, "bold"),
    fg=DOURADO,
    bg=AZUL
).pack()

# Criação da grade onde os números serão organizados
grade = tk.Frame(painel_numeros, bg=AZUL)
grade.pack()

# Dicionário que armazena os botões de cada número
botoes = {}

# Laço de repetição que cria os números de 1 até 75
for numero in range(1, 76):

    # Criação visual de cada número no painel
    botao = tk.Label(
        grade,
        text=str(numero),
        font=("Arial", 10, "bold"),
        fg=PRETO,
        bg=BRANCO,
        width=4,
        height=1,
        relief="raised",
        bd=2
    )

    # Organiza os números em linhas e colunas
    botao.grid(
        row=(numero - 1) // 15,
        column=(numero - 1) % 15,
        padx=3,
        pady=3
    )

    # Guarda cada número no dicionário para permitir alterações posteriores
    botoes[numero] = botao

# Criação do rodapé da interface
rodape = tk.Frame(janela, bg=AZUL)
rodape.pack(fill="x", pady=8)

# Texto de identificação no rodapé
tk.Label(
    rodape,
    text="MÁFIA DA SORTE 🍀",
    font=("Arial", 11, "bold"),
    fg=DOURADO,
    bg=AZUL
).pack(side="right", padx=30)

# Atalho de teclado: ENTER executa um novo sorteio
janela.bind("<Return>", lambda evento: sortear())

# Atalho de teclado: CTRL + R reinicia a partida
janela.bind("<Control-r>", lambda evento: reiniciar())

# Mantém a janela aberta e executando o programa
janela.mainloop()