
import webview
from pathlib import Path
import subprocess
import sys

from processamento.carregar_imagem import (carregar_imagem, imagem_para_base64, base64_para_imagem)
from processamento.tons_de_cinza import converter_para_cinza
from processamento.brilho_contraste import aplicar_brilho_contraste
from processamento.segmentacao import aplicar_limiarizacao
from processamento.convolucao import aplicar_convolucao
from processamento.diferenca import aplicar_diferenca
from processamento.morfologia import aplicar_morfologia
from processamento.complemento import aplicar_complemento
from processamento.salvar_imagem import salvar_imagem

CAMINHO_FRONTEND = Path(__file__).parent / "frontend" / "dist" / "index.html"


class API:
    def __init__(self):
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
        return {
            "sucesso": True,
            "mensagem": "Comunicação entre React e Python funcionando!"
        }

    def selecionar_imagem(self):
        arquivos = webview.windows[0].create_file_dialog(
            webview.OPEN_DIALOG,
            allow_multiple=False,
            file_types=("Imagens PNG (*.png)",)
        )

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

            return {
                "sucesso": True,
                "caminho": caminho,
                "nome": Path(caminho).name,
                "imagem": imagem_base64,
                "altura": len(imagem),
                "largura": len(imagem[0])
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "mensagem": str(erro)
            }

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

    def processar_brilho_contraste(self, imagem_entrada_base64, brilho, contraste):
        """
        Aplica ajustes de brilho e contraste
        na imagem carregada.
        """

        try:
            if not imagem_entrada_base64:
                raise ValueError("Nenhuma imagem de entrada foi recebida.")

            imagem_entrada = base64_para_imagem(imagem_entrada_base64)

            imagem_processada = aplicar_brilho_contraste(
                imagem_entrada,
                brilho,
                contraste
            )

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

    def processar_segmentacao(self, imagem_entrada_base64, limiar):
        """
        Aplica a limiarização global em uma imagem em tons de cinza.
        """

        try:
            if not imagem_entrada_base64:
                raise ValueError("Nenhuma imagem de entrada foi recebida.")

            # Converte a imagem recebida em Base64 para uma matriz de pixels.
            imagem_entrada = base64_para_imagem(imagem_entrada_base64)

            # Executa o algoritmo de limiarização.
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

            imagem_entrada = base64_para_imagem(imagem_entrada_base64)

            imagem_processada = aplicar_convolucao(
                imagem_entrada,
                tipo,
                tamanho_mascara,
                pesos_mascara
            )

            imagem_base64 = imagem_para_base64(imagem_processada)

            return {
                "sucesso": True,
                "imagem": imagem_base64,
                "altura": len(imagem_processada),
                "largura": len(imagem_processada[0])
            }

        except Exception as erro:
            return {"sucesso": False, "mensagem": str(erro)}

    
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
            mascara = [
                elemento_estruturante[i:i + tamanho_mascara]
                for i in range(0, tamanho_mascara ** 2, tamanho_mascara)
            ]

            # Converte a imagem recebida em Base64 para uma matriz de pixels.
            imagem_entrada = base64_para_imagem(imagem_entrada_base64)

            # Executa a operação morfológica com a máscara personalizada.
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

            # Salva a imagem processada.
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



def iniciar_aplicacao():
    print("Preparando a interface do PSE-Image...")

    # Localiza a pasta do frontend.
    caminho_frontend = Path(__file__).parent / "frontend"

    # Executa o build do React automaticamente.
    subprocess.run(
        ["npm.cmd", "run", "build"],
        cwd=caminho_frontend,
        check=True,
        shell=True
    )

    print("Interface preparada com sucesso!")

    api = API()

    webview.create_window(
        title="PSE-Image",
        url=CAMINHO_FRONTEND.as_uri(),
        width=1400,
        height=900,
        min_size=(1000, 650),
        background_color="#17131f",
        js_api=api
    )

    webview.start(debug=False)


if __name__ == "__main__":
    iniciar_aplicacao()
