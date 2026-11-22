
def aplicar_convolucao(imagem: list, tipo: str, tamanho_mascara: int = 3) -> list:
    """
    Aplica um filtro de convolução em uma imagem em tons de cinza.

    """

    if not imagem or not imagem[0]:
        raise ValueError("A imagem de entrada está vazia.")

    if tipo not in ("media", "mediana", "laplaciano"):
        raise ValueError("Tipo de convolução inválido.")

    if tamanho_mascara not in (3, 5):
        raise ValueError("O tamanho da máscara deve ser 3 ou 5.")

    altura = len(imagem)
    largura = len(imagem[0])

    for linha in imagem:
        if len(linha) != largura:
            raise ValueError("A imagem possui linhas com tamanhos diferentes.")

        for pixel in linha:
            if not isinstance(pixel, (int, float)) or isinstance(pixel, bool):
                raise ValueError("A imagem deve estar em tons de cinza.")

            if pixel < 0 or pixel > 255:
                raise ValueError("Os pixels devem estar entre 0 e 255.")

    raio = tamanho_mascara // 2
    imagem_processada = []

    for y in range(altura):
        nova_linha = []

        for x in range(largura):

            valores = []

            for deslocamento_y in range(-raio, raio + 1):
                for deslocamento_x in range(-raio, raio + 1):

                    posicao_y = y + deslocamento_y
                    posicao_x = x + deslocamento_x

                    # Nas bordas, repete o pixel mais próximo.
                    posicao_y = max(0, min(altura - 1, posicao_y))
                    posicao_x = max(0, min(largura - 1, posicao_x))

                    valores.append(imagem[posicao_y][posicao_x])

            if tipo == "media":
                resultado = sum(valores) / len(valores)

            elif tipo == "mediana":
                valores_ordenados = sorted(valores)
                meio = len(valores_ordenados) // 2
                resultado = valores_ordenados[meio]

            else:
                if tamanho_mascara == 3:
                    mascara = [
                        [0, -1, 0],
                        [-1, 4, -1],
                        [0, -1, 0]
                    ]
                else:
                    mascara = [
                        [0, 0, -1, 0, 0],
                        [0, -1, -1, -1, 0],
                        [-1, -1, 12, -1, -1],
                        [0, -1, -1, -1, 0],
                        [0, 0, -1, 0, 0]
                    ]

                resultado = 0
                indice = 0

                for linha_mascara in mascara:
                    for coeficiente in linha_mascara:
                        resultado += valores[indice] * coeficiente
                        indice += 1

                resultado = abs(resultado)

            resultado = round(resultado)
            resultado = max(0, min(255, resultado))

            nova_linha.append(resultado)

        imagem_processada.append(nova_linha)

    return imagem_processada
