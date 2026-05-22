arquivo = open("texto.txt", "w")

texto = list()

texto.append("Python é uma linguagem poderosa.\n")
texto.append("Manipulação de arquivos é importante.\n")
texto.append("Programação orientada a objetos facilita o desenvolvimento.\n")

arquivo.writelines(texto)

arquivo.close()

print("Arquivo criado com sucesso.")