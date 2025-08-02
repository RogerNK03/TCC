import os
from PIL import Image

def ler_valores_pixels_imagem(caminho_imagem):
    imagem = Image.open(caminho_imagem)
    pixels = imagem.getdata()
    return set(pixels)

def ler_valores_pixels_pasta(caminho_pasta):
    arquivos_png = [arquivo for arquivo in os.listdir(caminho_pasta) if arquivo.endswith('.png')]

    valores_unicos = set()

    for arquivo in arquivos_png:
        caminho_imagem = os.path.join(caminho_pasta, arquivo)
        valores_unicos_imagem = ler_valores_pixels_imagem(caminho_imagem)
        valores_unicos.update(valores_unicos_imagem)
        

    print(f'Valores únicos de todos os pixels das imagens: {valores_unicos}')

# Caminho da pasta contendo as imagens png
caminho_pasta = './todas_negativas/masks_binary'

ler_valores_pixels_pasta(caminho_pasta)