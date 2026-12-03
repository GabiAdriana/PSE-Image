# Bibliotecas utilizadas para converter e salvar a imagem.
import cv2
import numpy as np


# ============================================================
# SALVAMENTO DA IMAGEM
# ============================================================

def salvar_imagem(imagem: list, caminho: str) -> bool:
    """
    Salva uma imagem em tons de cinza no formato PNG.
    """

    # Verifica se a imagem possui pixels.
    if not imagem or not imagem[0]:
        raise ValueError("A imagem está vazia.")

    # Converte a matriz de listas Python para um array NumPy,
    # utilizando valores inteiros de 8 bits (0 a 255).
    matriz = np.array(imagem, dtype=np.uint8)

    # Salva a matriz no caminho informado pelo usuário.
    # O OpenCV identifica o formato PNG pela extensão do arquivo.
    sucesso = cv2.imwrite(caminho, matriz)

    # Verifica se a gravação foi realizada corretamente.
    if not sucesso:
        raise ValueError("Não foi possível salvar a imagem.")

    # Retorna True para indicar que a imagem foi salva com sucesso.
    return True