import os 
#1. criar uma pasta chamada "projeto"
nome_projeto = "projeto"
if not os.path.exists(nome_projeto):
    os.mkdir(nome_projeto)
    print("pasta 'projeto'  criada!")
else:
     print("a pasta 'projeto' já existe.")


# 2. Criar arquivos dentro da pasta: matematica.txt, portugues.txt, ciencias.txt
arquivos = ["matematica.txt", "portugues.txt", "ciencias.txt"]
for nome in arquivos:
    caminho = os.path.join(nome_projeto, nome)
    with open(caminho, "w") as arq:
        arq.write(f"Arquivo de {nome.replace('.txt', '')}\n")
    print(f"{nome} criado dentro da pasta 'projeto'")

# 3. Listar os arquivos criados na tela
print("\nArquivos dentro da pasta 'projeto':")
for item in os.listdir(nome_projeto):
    print(item)
# 4. Renomear um dos arquivos para historia.txt
caminho_antigo = os.path.join(nome_projeto, "portugues.txt")
caminho_novo = os.path.join(nome_projeto, "historia.txt")
if os.path.exists(caminho_antigo):
    os.rename(caminho_antigo, caminho_novo)
    print("\nArquivo 'portugues.txt' renomeado para 'historia.txt'")
else:
    print("\nArquivo 'portugues.txt' não encontrado para renomear.")

# 5. Remover um dos arquivos (com verificação)
arquivo_para_apagar = os.path.join(nome_projeto, "ciencias.txt")
if os.path.exists(arquivo_para_apagar):
    os.remove(arquivo_para_apagar)
    print("Arquivo 'ciencias.txt' removido.")
else:
    print("Arquivo 'ciencias.txt' não encontrado para remoção.")