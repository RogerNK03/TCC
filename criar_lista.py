import os

def criar_lista_arquivos(caminho_pasta, nome_arquivo_saida):
    with open(nome_arquivo_saida, 'w') as arquivo_saida:
        # Itera sobre todos os arquivos na pasta
        for nome_arquivo in os.listdir(caminho_pasta):
            caminho_completo = os.path.join(caminho_pasta, nome_arquivo)

            # Escreve a linha no formato /default/nome-arquivo defaultannot/nome-arquivo
            linha = f"/default/{nome_arquivo} defaultannot/{nome_arquivo.replace('.jpg', '.png')}\n"
            arquivo_saida.write(linha)

    print(f"Lista de arquivos gerada com sucesso em: {nome_arquivo_saida}")

if __name__ == "_main_":
    # Substitua "caminho_da_pasta" pelo caminho real da sua pasta de arquivos
    pasta_arquivos = "C:\\Users\\Roger\\Desktop\\TCC\\todas_negativas\\masks_binary"

    # Substitua "lista_arquivos.txt" pelo nome desejado para o arquivo de saída
    nome_arquivo_saida = "C:\\Users\\Roger\\Desktop\\TCC\\todas_negativas\\default.txt"

    criar_lista_arquivos(pasta_arquivos, nome_arquivo_saida)