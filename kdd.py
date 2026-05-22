import time

palavras = list()

with open("loremipsum.txt", "r") as arquivo:

    for linha in arquivo:

        lista = linha.split()

        for palavra in lista:

            palavras.append(palavra)


# =========================
# BUBBLE SORT
# =========================

bubble = palavras.copy()

inicio = time.time()

for i in range(len(bubble)):

    for j in range(0, len(bubble) - i - 1):

        if bubble[j] > bubble[j + 1]:

            temp = bubble[j]

            bubble[j] = bubble[j + 1]

            bubble[j + 1] = temp

fim = time.time()

print("\nBubble Sort:")
print(bubble)

print("Tempo:", fim - inicio)


# =========================
# SELECTION SORT
# =========================

selection = palavras.copy()

inicio = time.time()

for i in range(len(selection)):

    menor = i

    for j in range(i + 1, len(selection)):

        if selection[menor] > selection[j]:

            menor = j

    temp = selection[i]

    selection[i] = selection[menor]

    selection[menor] = temp

fim = time.time()

print("\nSelection Sort:")
print(selection)

print("Tempo:", fim - inicio)


# =========================
# SORT NATIVO
# =========================

nativo = palavras.copy()

inicio = time.time()

nativo.sort()

fim = time.time()

print("\nSort Nativo:")
print(nativo)

print("Tempo:", fim - inicio)


# =========================
# GERAR TXT FINAL
# =========================

with open("palavras_ordenadas.txt", "w") as arquivo:

    for palavra in nativo:

        arquivo.write(palavra + "\n")

print("\nArquivo palavras_ordenadas.txt criado.")