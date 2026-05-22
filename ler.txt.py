arquivo = open("loremipsum.txt", "r")

conteudo = arquivo.read()

print("Conteúdo completo:\n")
print(conteudo)

arquivo.close()

arquivo = open("loremipsum.txt", "r")

print("\nPrimeira linha:")
print(arquivo.readline())

arquivo.close()

arquivo = open("loremipsum.txt", "r")

conteudo = arquivo.read()

print("\n3 primeiros caracteres:")
print(conteudo[:3])

arquivo.close()

print("\nUsando WITH:\n")

with open("loremipsum.txt", "r") as arquivo:

    conteudo = arquivo.read()

    print(conteudo)