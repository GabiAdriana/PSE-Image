
import cv2
import numpy as np


def salvar_imagem(imagem: list, caminho: str) -> bool:
    """
    Salva uma imagem em tons de cinza no formato PNG.
    """

    if not imagem or not imagem[0]:
        raise ValueError("A imagem está vazia.")

    matriz = np.array(imagem, dtype=np.uint8)

    sucesso = cv2.imwrite(caminho, matriz)

    if not sucesso:
        raise ValueError("Não foi possível salvar a imagem.")

    return True
