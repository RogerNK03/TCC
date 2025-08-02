from PIL import Image
import os

def aplicar_threshold(img_path, output_path):
    imagem = Image.open(img_path).convert('L')
    imagem_threshold = imagem.point(lambda p: 0 if p < 127 else 255)
    imagem_threshold_colorida = Image.merge("RGB", (imagem_threshold, imagem_threshold, imagem_threshold))

    nome_arquivo = os.path.basename(img_path)
    caminho_saida = os.path.join(output_path, nome_arquivo.replace('.jpg', '.png'))
    imagem_threshold_colorida.save(caminho_saida, format='PNG', icc_profile='')

    print(f"Imagem processada e salva em: {caminho_saida}")

def processar_imagens(pasta_entrada, pasta_saida):
    if not os.path.exists(pasta_saida):
        os.makedirs(pasta_saida)

    for nome_arquivo in os.listdir(pasta_entrada):
        caminho_completo = os.path.join(pasta_entrada, nome_arquivo)
        try:
            aplicar_threshold(caminho_completo, pasta_saida)
        except Exception as e:
            print(f"Erro ao processar {nome_arquivo}: {e}")

# <-- Correção aqui
if __name__ == "__main__":
    print("Iniciando processamento...")
    pasta_entrada = "./todas_negativas/masks"
    pasta_saida = "./todas_negativas/masks_binary"
    processar_imagens(pasta_entrada, pasta_saida)
