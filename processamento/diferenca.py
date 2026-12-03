def aplicar_padding(imagem: list, altura: int, largura: int) -> list:
    """
    Centraliza a imagem em uma matriz maior, preenchendo
    as regiões vazias com pixels pretos (valor 0).
    """

    altura_original = len(imagem)
    largura_original = len(imagem[0])

    # Calcula o deslocamento para centralizar a imagem.
    inicio_y = (altura - altura_original) // 2
    inicio_x = (largura - largura_original) // 2

    # Cria uma matriz preenchida com pixels pretos.
    imagem_com_padding = [
        [0 for _ in range(largura)]
        for _ in range(altura)
    ]

    # Copia os pixels originais para o centro da matriz.
    for y in range(altura_original):
        for x in range(largura_original):
            imagem_com_padding[inicio_y + y][inicio_x + x] = imagem[y][x]

    return imagem_com_padding

def aplicar_diferenca(imagem_a: list, imagem_b: list) -> list:
    """
    Calcula a diferença absoluta entre duas imagens em tons de cinza.

        resultado = |pixel_a - pixel_b|
    """

    # Verifica se as imagens estão vazias.
    if not imagem_a or not imagem_b:
        raise ValueError("As imagens de entrada não podem estar vazias.")

    # Obtém as dimensões das imagens.
    altura_a = len(imagem_a)
    largura_a = len(imagem_a[0])

    altura_b = len(imagem_b)
    largura_b = len(imagem_b[0])

    # Verifica se todas as linhas possuem a mesma largura
    # e se os pixels estão dentro do intervalo permitido.
    for imagem in (imagem_a, imagem_b):
        for linha in imagem:
            if len(linha) != len(imagem[0]):
                raise ValueError(
                    "A imagem possui linhas com tamanhos diferentes."
                )

            for pixel in linha:
                if (
                    not isinstance(pixel, (int, float))
                    or isinstance(pixel, bool)
                ):
                    raise ValueError(
                        "As imagens devem estar em tons de cinza."
                    )

                if pixel < 0 or pixel > 255:
                    raise ValueError(
                        "Os pixels devem estar entre 0 e 255."
                    )

    # Define as dimensões da imagem resultante.
    altura = max(altura_a, altura_b)
    largura = max(largura_a, largura_b)

    # Ajusta as duas imagens para possuírem as mesmas dimensões.
    imagem_a = aplicar_padding(imagem_a, altura, largura)
    imagem_b = aplicar_padding(imagem_b, altura, largura)

    # Cria a imagem que armazenará os resultados.
    imagem_resultado = []

    # Percorre todas as posições das imagens.
    for y in range(altura):
        nova_linha = []

        for x in range(largura):

            # Obtém os pixels da mesma posição.
            pixel_a = imagem_a[y][x]
            pixel_b = imagem_b[y][x]

            # Calcula a diferença absoluta.
            resultado = abs(pixel_a - pixel_b)

            # Arredonda o resultado para um valor inteiro.
            resultado = round(resultado)

            # Garante que o resultado esteja entre 0 e 255.
            resultado = max(0, min(255, resultado))

            nova_linha.append(resultado)

        imagem_resultado.append(nova_linha)

    return imagem_resultado
