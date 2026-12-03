# ============================================================
# IMPORTAÇÕES
# ============================================================

import webview
from pathlib import Path
import subprocess
import sys

# Funções responsáveis pela leitura, conversão e tratamento
# das imagens utilizadas pela aplicação.
from processamento.carregar_imagem import (carregar_imagem, imagem_para_base64, base64_para_imagem)
from processamento.tons_de_cinza import converter_para_cinza
from processamento.brilho_contraste import aplicar_brilho_contraste
from processamento.segmentacao import aplicar_limiarizacao
from processamento.convolucao import aplicar_convolucao
from processamento.diferenca import aplicar_diferenca
from processamento.morfologia import aplicar_morfologia
from processamento.complemento import aplicar_complemento
from processamento.salvar_imagem import salvar_imagem


# Caminho do arquivo HTML gerado pela compilação do frontend.
# É esse arquivo que será carregado na janela do aplicativo.
CAMINHO_FRONTEND = Path(__file__).parent / "frontend" / "dist" / "index.html"

# Caminho das imagens de exemplo incluídas no projeto.
# Quando executado pelo Python, utiliza a pasta Imagens da raiz.
# Quando executado pelo executável, utiliza os arquivos empacotados.
if getattr(sys, "frozen", False):
    CAMINHO_IMAGENS = Path(sys._MEIPASS) / "Imagens"
else:
    CAMINHO_IMAGENS = Path(__file__).parent / "Imagens"

# ============================================================
# API DE COMUNICAÇÃO ENTRE PYTHON E REACT
# ============================================================

class API:
    """
    Disponibiliza funções Python que podem ser chamadas pela
    interface React por meio do pywebview.
    """

    def __init__(self):
        # Armazena a imagem atual e seu caminho de origem.
        self.imagem_atual = None
        self.caminho_imagem_atual = None

    def receber_imagem(self, imagem):
        """
        Recebe uma matriz de pixels enviada pelo React
        e disponibiliza para os algoritmos de processamento.
        """

        if not imagem:
            raise ValueError("Nenhuma imagem foi recebida.")

        self.imagem_atual = imagem

        return {
            "sucesso": True
        }

    def testar_comunicacao(self):
        # Verifica se a comunicação entre a interface e o Python
        # está funcionando corretamente.
        return {
            "sucesso": True,
            "mensagem": "Comunicação entre React e Python funcionando!"
        }

    # --------------------------------------------------------
    # CARREGAMENTO DE IMAGENS
    # --------------------------------------------------------

    def selecionar_imagem(self):
        # Abre a janela de seleção de arquivos do sistema.
        # A aplicação permite selecionar arquivos no formato PNG.
        arquivos = webview.windows[0].create_file_dialog(
            webview.OPEN_DIALOG,
            allow_multiple=False,
            file_types=("Imagens PNG (*.png)",)
        )

        # Encerra a operação caso o usuário cancele a seleção.
        if not arquivos:
            return None

        caminho = arquivos[0]

        try:
            # Carrega a imagem como listas nativas do Python.
            imagem = carregar_imagem(caminho)

            # Guarda os pixels para utilização pelos algoritmos.
            self.imagem_atual = imagem
            self.caminho_imagem_atual = caminho

            # Gera a representação da imagem para o React.
            imagem_base64 = imagem_para_base64(imagem)

            # Retorna os dados da imagem para a interface,
            # incluindo seu caminho, nome e dimensões.
            return {
                "sucesso": True,
                "caminho": caminho,
                "nome": Path(caminho).name,
                "imagem": imagem_base64,
                "altura": len(imagem),
                "largura": len(imagem[0])
            }

        except Exception as erro:
            # Retorna a mensagem caso ocorra algum erro
            # durante o carregamento da imagem.
            return {
                "sucesso": False,
                "mensagem": str(erro)
            }

    def listar_imagens_projeto(self):
        """
        Retorna os nomes das imagens PNG disponíveis na pasta do projeto.
        """

        try:
            # Verifica se a pasta de imagens existe.
            if not CAMINHO_IMAGENS.exists():
                raise FileNotFoundError("Pasta de imagens do projeto não encontrada.")

            # Obtém os arquivos PNG disponíveis na pasta.
            arquivos = sorted(
                CAMINHO_IMAGENS.glob("*.png"),
                key=lambda arquivo: arquivo.name.lower()
            )

            return {
                "sucesso": True,
                "imagens": [arquivo.name for arquivo in arquivos]
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "mensagem": str(erro)
            }

    def selecionar_imagem_projeto(self, nome):
        """
        Carrega uma imagem PNG disponível na pasta do projeto.
        """

        try:
            # Impede que o nome informado acesse arquivos fora da pasta.
            if Path(nome).name != nome:
                raise ValueError("Nome de arquivo inválido.")

            caminho = (CAMINHO_IMAGENS / nome).resolve()

            # Verifica se o arquivo pertence à pasta de imagens.
            if caminho.parent != CAMINHO_IMAGENS.resolve():
                raise ValueError("Caminho de imagem inválido.")

            # Carrega a imagem como uma matriz de pixels.
            imagem = carregar_imagem(str(caminho))

            # Guarda os pixels e o caminho da imagem selecionada.
            self.imagem_atual = imagem
            self.caminho_imagem_atual = str(caminho)

            # Converte a imagem para Base64 para enviar ao React.
            imagem_base64 = imagem_para_base64(imagem)

            return {
                "sucesso": True,
                "caminho": str(caminho),
                "nome": caminho.name,
                "imagem": imagem_base64,
                "altura": len(imagem),
                "largura": len(imagem[0])
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "mensagem": str(erro)
            }

    
    # --------------------------------------------------------
    # PROCESSAMENTO EM TONS DE CINZA
    # --------------------------------------------------------

    def processar_tons_de_cinza(self, imagem_entrada_base64):
        try:
            if not imagem_entrada_base64:
                raise ValueError("Nenhuma imagem de entrada foi recebida.")

            # Converte a imagem recebida em Base64 para uma matriz de pixels.
            imagem_entrada = base64_para_imagem(imagem_entrada_base64)

            # Executa o algoritmo de conversão para tons de cinza.
            imagem_cinza = converter_para_cinza(imagem_entrada)

            # Converte o resultado para Base64 para enviar ao React.
            imagem_base64 = imagem_para_base64(imagem_cinza)

            return {
                "sucesso": True,
                "imagem": imagem_base64,
                "altura": len(imagem_cinza),
                "largura": len(imagem_cinza[0])
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "mensagem": str(erro)
            }

    # --------------------------------------------------------
    # AJUSTE DE BRILHO E CONTRASTE
    # --------------------------------------------------------

    def processar_brilho_contraste(self, imagem_entrada_base64, brilho, contraste):
        """
        Aplica ajustes de brilho e contraste
        na imagem carregada.
        """

        try:
            if not imagem_entrada_base64:
                raise ValueError("Nenhuma imagem de entrada foi recebida.")

            # Recupera a matriz de pixels recebida da interface.
            imagem_entrada = base64_para_imagem(imagem_entrada_base64)

            # Executa o algoritmo com os valores de brilho e contraste
            # definidos pelo usuário.
            imagem_processada = aplicar_brilho_contraste(
                imagem_entrada,
                brilho,
                contraste
            )

            # Prepara o resultado para ser enviado ao React.
            imagem_base64 = imagem_para_base64(imagem_processada)

            return {
                "sucesso": True,
                "imagem": imagem_base64,
                "altura": len(imagem_processada),
                "largura": len(imagem_processada[0])
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "mensagem": str(erro)
            }

    # --------------------------------------------------------
    # SEGMENTAÇÃO
    # --------------------------------------------------------

    def processar_segmentacao(self, imagem_entrada_base64, limiar):
        """
        Aplica a limiarização global em uma imagem em tons de cinza.
        """

        try:
            if not imagem_entrada_base64:
                raise ValueError("Nenhuma imagem de entrada foi recebida.")

            # Converte a imagem recebida em Base64 para uma matriz de pixels.
            imagem_entrada = base64_para_imagem(imagem_entrada_base64)

            # Executa o algoritmo de limiarização utilizando
            # o valor de limiar informado pelo usuário.
            imagem_segmentada = aplicar_limiarizacao(
                imagem_entrada,
                limiar
            )

            # Converte o resultado para Base64 para enviar ao React.
            imagem_base64 = imagem_para_base64(imagem_segmentada)

            return {
                "sucesso": True,
                "imagem": imagem_base64,
                "altura": len(imagem_segmentada),
                "largura": len(imagem_segmentada[0])
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "mensagem": str(erro)
            }

    # --------------------------------------------------------
    # CONVOLUÇÃO
    # --------------------------------------------------------

    def processar_convolucao(
        self,
        imagem_entrada_base64,
        tipo,
        tamanho_mascara,
        pesos_mascara=None
    ):
        try:
            if not imagem_entrada_base64:
                raise ValueError("Nenhuma imagem de entrada foi recebida.")

            # Recupera a imagem enviada pela interface.
            imagem_entrada = base64_para_imagem(imagem_entrada_base64)

            # Executa a convolução de acordo com o tipo,
            # o tamanho da máscara e seus pesos.
            imagem_processada = aplicar_convolucao(
                imagem_entrada,
                tipo,
                tamanho_mascara,
                pesos_mascara
            )

            # Converte a imagem processada para envio ao React.
            imagem_base64 = imagem_para_base64(imagem_processada)

            return {
                "sucesso": True,
                "imagem": imagem_base64,
                "altura": len(imagem_processada),
                "largura": len(imagem_processada[0])
            }

        except Exception as erro:
            return {"sucesso": False, "mensagem": str(erro)}

    # --------------------------------------------------------
    # DIFERENÇA ENTRE DUAS IMAGENS
    # --------------------------------------------------------

    def processar_diferenca(self, imagem_a_base64, imagem_b_base64):
        """
        Calcula a diferença absoluta entre duas imagens em tons de cinza.
        """

        try:
            if not imagem_a_base64 or not imagem_b_base64:
                raise ValueError(
                    "As duas imagens de entrada devem ser informadas."
                )

            # Converte as duas imagens de Base64 para matrizes de pixels.
            imagem_a = base64_para_imagem(imagem_a_base64)
            imagem_b = base64_para_imagem(imagem_b_base64)

            # Executa o algoritmo de diferença.
            imagem_resultado = aplicar_diferenca(
                imagem_a,
                imagem_b
            )

            # Converte o resultado para Base64 para enviar ao React.
            imagem_base64 = imagem_para_base64(imagem_resultado)

            return {
                "sucesso": True,
                "imagem": imagem_base64,
                "altura": len(imagem_resultado),
                "largura": len(imagem_resultado[0])
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "mensagem": str(erro)
            }

    # --------------------------------------------------------
    # OPERAÇÕES MORFOLÓGICAS
    # --------------------------------------------------------

    def processar_morfologia(
        self,
        imagem_entrada_base64,
        operacao,
        tamanho_mascara,
        elemento_estruturante
    ):
        """
        Aplica uma operação morfológica em uma imagem em tons de cinza,
        utilizando o elemento estruturante recebido da interface.
        """

        try:
            if not imagem_entrada_base64:
                raise ValueError("Nenhuma imagem de entrada foi recebida.")

            # Verifica se a máscara recebida possui o tamanho correto.
            if not isinstance(elemento_estruturante, list):
                raise ValueError("Elemento estruturante inválido.")

            if len(elemento_estruturante) != tamanho_mascara ** 2:
                raise ValueError("A quantidade de elementos da máscara é inválida.")

            # Transforma o vetor recebido em uma matriz.
            # Cada linha recebe a quantidade de elementos definida
            # pelo tamanho da máscara.
            mascara = [
                elemento_estruturante[i:i + tamanho_mascara]
                for i in range(0, tamanho_mascara ** 2, tamanho_mascara)
            ]

            # Converte a imagem recebida em Base64 para uma matriz de pixels.
            imagem_entrada = base64_para_imagem(imagem_entrada_base64)

            # Executa a operação morfológica escolhida pelo usuário,
            # utilizando o elemento estruturante configurado na interface.
            imagem_processada = aplicar_morfologia(
                imagem_entrada,
                operacao,
                tamanho_mascara,
                mascara
            )

            # Converte o resultado para Base64 para enviar ao React.
            imagem_base64 = imagem_para_base64(imagem_processada)

            return {
                "sucesso": True,
                "imagem": imagem_base64,
                "altura": len(imagem_processada),
                "largura": len(imagem_processada[0])
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "mensagem": str(erro)
            }

    # --------------------------------------------------------
    # COMPLEMENTO DA IMAGEM
    # --------------------------------------------------------

    def processar_complemento(self, imagem_entrada_base64):
        """
        Aplica o complemento em uma imagem em tons de cinza.
        """

        try:
            if not imagem_entrada_base64:
                raise ValueError("Nenhuma imagem de entrada foi recebida.")

            # Converte a imagem Base64 em uma matriz de pixels.
            imagem_entrada = base64_para_imagem(imagem_entrada_base64)

            # Executa o algoritmo de complemento.
            imagem_processada = aplicar_complemento(imagem_entrada)

            # Converte o resultado para Base64.
            imagem_base64 = imagem_para_base64(imagem_processada)

            return {
                "sucesso": True,
                "imagem": imagem_base64,
                "altura": len(imagem_processada),
                "largura": len(imagem_processada[0])
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "mensagem": str(erro)
            }

    # --------------------------------------------------------
    # SALVAMENTO DE IMAGENS
    # --------------------------------------------------------

    def salvar_imagem_api(self, imagem_entrada_base64, nome_arquivo):
        """
        Abre a janela para escolher onde salvar a imagem processada.
        """

        try:
            if not imagem_entrada_base64:
                raise ValueError("Nenhuma imagem de entrada foi recebida.")

            # Converte a imagem Base64 em uma matriz de pixels.
            imagem_entrada = base64_para_imagem(imagem_entrada_base64)

            # Abre a janela do Windows para escolher o local do arquivo.
            # O nome sugerido é mantido com a extensão PNG.
            caminho_arquivo = webview.windows[0].create_file_dialog(
                webview.SAVE_DIALOG,
                save_filename=f"{Path(nome_arquivo).stem}.png",
                file_types=("Imagens PNG (*.png)",)
            )

            # Verifica se o usuário cancelou o salvamento.
            if not caminho_arquivo:
                return {
                    "sucesso": False,
                    "cancelado": True,
                    "mensagem": "Salvamento cancelado."
                }

            # Obtém o caminho escolhido.
            # O pywebview pode retornar uma tupla com os caminhos selecionados.
            if isinstance(caminho_arquivo, (list, tuple)):
                caminho = caminho_arquivo[0]
            else:
                caminho = caminho_arquivo

            # Garante a extensão PNG.
            if not caminho.lower().endswith(".png"):
                caminho += ".png"

            # Salva a imagem processada no caminho escolhido.
            salvar_imagem(imagem_entrada, caminho)

            return {
                "sucesso": True,
                "caminho": caminho,
                "nome": Path(caminho).name
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "cancelado": False,
                "mensagem": str(erro)
            }


# ============================================================
# INICIALIZAÇÃO DO APLICATIVO
# ============================================================

def iniciar_aplicacao():
    print("Iniciando o PSE-Image...")

    # Cria a instância da API que será disponibilizada ao React.
    api = API()

    # Cria a janela principal e carrega a interface compilada.
    # A API permite que o JavaScript chame as funções Python.
    webview.create_window(
        title="PSE-Image",
        url=CAMINHO_FRONTEND.as_uri(),
        width=1400,
        height=900,
        min_size=(1000, 650),
        background_color="#17131f",
        js_api=api
    )

    # Inicia o aplicativo e mantém a janela aberta.
    webview.start(debug=False)


# Executa a inicialização somente quando este arquivo
# é iniciado diretamente pelo Python.
if __name__ == "__main__":
    iniciar_aplicacao()