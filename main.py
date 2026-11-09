
import webview
from pathlib import Path

from processamento.carregar_imagem import (
    carregar_imagem,
    imagem_para_base64
)
from processamento.tons_de_cinza import converter_para_cinza


CAMINHO_FRONTEND = Path(__file__).parent / "frontend" / "dist" / "index.html"


class API:
    def __init__(self):
        self.imagem_atual = None
        self.caminho_imagem_atual = None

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

    def processar_tons_de_cinza(self):
        """
        Converte a imagem carregada para tons de cinza
        e retorna o resultado em Base64.
        """

        try:
            if self.imagem_atual is None:
                raise ValueError("Carregue uma imagem antes de executar o processamento.")

            imagem_cinza = converter_para_cinza(self.imagem_atual)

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

def iniciar_aplicacao():
    if not CAMINHO_FRONTEND.exists():
        raise FileNotFoundError(
            "Interface não encontrada. Execute o build do frontend primeiro."
        )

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

    webview.start(debug=True)


if __name__ == "__main__":
    iniciar_aplicacao()
