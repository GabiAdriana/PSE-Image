
import base64
from pathlib import Path

import cv2
import numpy as np


def carregar_imagem(caminho: str) -> list:
    """
    Carrega uma imagem PNG e transforma seus pixels em listas Python.

    """

    arquivo = Path(caminho)

    if not arquivo.exists():
        raise FileNotFoundError("Arquivo de imagem não encontrado.")

    if arquivo.suffix.lower() != ".png":
        raise ValueError("Formato não suportado. Selecione uma imagem PNG.")

    imagem = cv2.imread(str(arquivo), cv2.IMREAD_UNCHANGED)

    if imagem is None:
        raise ValueError("Não foi possível carregar a imagem.")

    return imagem.tolist()


def imagem_para_base64(imagem: list) -> str:
    """
    Converte uma matriz de pixels em uma imagem PNG codificada em Base64.

    """

    imagem_array = np.array(imagem, dtype=np.uint8)

    sucesso, imagem_codificada = cv2.imencode(".png", imagem_array)

    if not sucesso:
        raise ValueError("Não foi possível codificar a imagem.")

    conteudo_base64 = base64.b64encode(
        imagem_codificada.tobytes()
    ).decode("utf-8")

    return f"data:image/png;base64,{conteudo_base64}"
