# ============================================================
# IMPORTAÇÕES
# ============================================================

import base64
from pathlib import Path

import cv2
import numpy as np


# ============================================================
# CONVERSÃO DE BASE64 PARA MATRIZ DE PIXELS
# ============================================================

def base64_para_imagem(imagem_base64: str) -> list:
    """
    Converte uma imagem PNG em Base64 para uma matriz
    de pixels representada por listas Python.
    """

    # Remove o cabeçalho da representação Base64, caso exista.
    # Exemplo: data:image/png;base64,
    conteudo = imagem_base64.split(",", 1)[-1]

    # Decodifica o conteúdo Base64, recuperando os dados binários.
    dados = base64.b64decode(conteudo)

    # Transforma os dados binários em um array de valores inteiros
    # sem sinal de 8 bits, utilizado para representar os pixels.
    imagem_array = np.frombuffer(dados, dtype=np.uint8)

    # Decodifica os dados da imagem utilizando o OpenCV.
    # IMREAD_UNCHANGED preserva os canais e informações originais.
    imagem = cv2.imdecode(imagem_array, cv2.IMREAD_UNCHANGED)

    # Verifica se a conversão foi realizada corretamente.
    if imagem is None:
        raise ValueError("Não foi possível converter a imagem recebida.")

    # Converte o array NumPy em listas nativas do Python,
    # formato utilizado pelos algoritmos de processamento.
    return imagem.tolist()


# ============================================================
# CARREGAMENTO DE IMAGENS DO COMPUTADOR
# ============================================================

def carregar_imagem(caminho: str) -> list:
    """
    Carrega uma imagem PNG e transforma seus pixels em listas Python.

    """

    # Cria um objeto Path para facilitar a verificação do arquivo.
    arquivo = Path(caminho)

    # Verifica se o arquivo informado realmente existe.
    if not arquivo.exists():
        raise FileNotFoundError("Arquivo de imagem não encontrado.")

    # Verifica a extensão para permitir somente arquivos PNG.
    if arquivo.suffix.lower() != ".png":
        raise ValueError("Formato não suportado. Selecione uma imagem PNG.")

    # Lê a imagem utilizando o OpenCV.
    # IMREAD_UNCHANGED mantém as características originais da imagem.
    imagem = cv2.imread(str(arquivo), cv2.IMREAD_UNCHANGED)

    # Verifica se a leitura foi realizada corretamente.
    if imagem is None:
        raise ValueError("Não foi possível carregar a imagem.")

    # Converte o array NumPy em listas nativas do Python.
    return imagem.tolist()


# ============================================================
# CONVERSÃO DE MATRIZ DE PIXELS PARA BASE64
# ============================================================

def imagem_para_base64(imagem: list) -> str:
    """
    Converte uma matriz de pixels em uma imagem PNG codificada em Base64.

    """

    # Converte a matriz recebida em um array NumPy de inteiros
    # sem sinal de 8 bits, formato utilizado para codificar a imagem.
    imagem_array = np.array(imagem, dtype=np.uint8)

    # Codifica o array como uma imagem PNG.
    # A variável sucesso indica se a codificação foi realizada.
    sucesso, imagem_codificada = cv2.imencode(".png", imagem_array)

    # Verifica se houve falha durante a codificação.
    if not sucesso:
        raise ValueError("Não foi possível codificar a imagem.")

    # Converte os dados binários da imagem codificada para Base64.
    conteudo_base64 = base64.b64encode(
        imagem_codificada.tobytes()
    ).decode("utf-8")

    # Retorna a imagem com o cabeçalho necessário para
    # que o React consiga utilizá-la diretamente como fonte.
    return f"data:image/png;base64,{conteudo_base64}"