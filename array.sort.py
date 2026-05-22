numeros = [45, 12, 89, 3, 56, 78, 1, 90, 23, 67, 34, 10, 5, 99, 41]

print("Array original:")
print(numeros)

numeros.sort()

print("\nOrdem crescente:")
print(numeros)

numeros.sort(reverse=True)

print("\nOrdem decrescente:")
print(numeros)

strings = [
    "nome",
    "dataNascimento",
    "cpf",
    "rg"
]

print("\nStrings originais:")
print(strings)

strings.sort()

print("\nStrings em ordem crescente:")
print(strings)

strings.sort(reverse=True)

print("\nStrings em ordem decrescente:")
print(strings)