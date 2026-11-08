import os
import sys

import webview

RAIZ = os.path.dirname(os.path.abspath(__file__))
PAGINA_BUILD = os.path.join(RAIZ, "frontend", "dist", "index.html")


class Api:
    """Funções Python que o JavaScript pode chamar."""

    def ola(self, nome):
        return f"Olá, {nome}! Aqui é o Python 🐍"


def main():
    modo_dev = "--dev" in sys.argv
    endereco = "http://localhost:5173" if modo_dev else PAGINA_BUILD
    webview.create_window("PSE-Image", endereco, js_api=Api(), width=1280, height=780)
    webview.start(debug=modo_dev)


if __name__ == "__main__":
    main()