# ============================================================
# AJUSTE DE DIMENSÕES DAS IMAGENS
# ============================================================

def aplicar_padding(imagem: list, altura: int, largura: int) -> list:
    """
    Centraliza a imagem em uma matriz maior, preenchendo
    as regiões vazias com pixels pretos (valor 0).
    """

    # Obtém as dimensões originais da imagem.
    altura_original = len(imagem)
    largura_original = len(imagem[0])

    # Calcula o deslocamento necessário para centralizar
    # a imagem dentro da nova matriz.
    inicio_y = (altura - altura_original) // 2
    inicio_x = (largura - largura_original) // 2

    # Cria uma nova matriz preenchida com pixels pretos (0),
    # utilizando as dimensões definidas para o resultado.
    imagem_com_padding = [
        [0 for _ in range(largura)]
        for _ in range(altura)
    ]

    # Copia os pixels da imagem original para a posição central
    # da nova matriz, preservando seus valores.
    for y in range(altura_original):
        for x in range(largura_original):
            imagem_com_padding[inicio_y + y][inicio_x + x] = imagem[y][x]

    # Retorna a imagem com as dimensões ajustadas.
    return imagem_com_padding


# ============================================================
# DIFERENÇA ENTRE DUAS IMAGENS
# ============================================================

def aplicar_diferenca(imagem_a: list, imagem_b: list) -> list:
    """
    Calcula a diferença absoluta entre duas imagens em tons de cinza.

        resultado = |pixel_a - pixel_b|
    """

    # Verifica se as imagens estão vazias.
    if not imagem_a or not imagem_b:
        raise ValueError("As imagens de entrada não podem estar vazias.")

    # Obtém a altura e a largura de cada imagem.
    altura_a = len(imagem_a)
    largura_a = len(imagem_a[0])

    altura_b = len(imagem_b)
    largura_b = len(imagem_b[0])

    # --------------------------------------------------------
    # VALIDAÇÃO DAS IMAGENS
    # --------------------------------------------------------

    # Percorre as duas imagens para verificar se possuem
    # linhas com larguras consistentes e pixels válidos.
    for imagem in (imagem_a, imagem_b):
        for linha in imagem:
            if len(linha) != len(imagem[0]):
                raise ValueError(
                    "A imagem possui linhas com tamanhos diferentes."
                )

            # Verifica se os pixels são valores numéricos.
            for pixel in linha:
                if (
                    not isinstance(pixel, (int, float))
                    or isinstance(pixel, bool)
                ):
                    raise ValueError(
                        "As imagens devem estar em tons de cinza."
                    )

                # Garante que os pixels estejam no intervalo de 0 a 255.
                if pixel < 0 or pixel > 255:
                    raise ValueError(
                        "Os pixels devem estar entre 0 e 255."
                    )

    # --------------------------------------------------------
    # PADRONIZAÇÃO DAS DIMENSÕES
    # --------------------------------------------------------

    # Define a maior altura e a maior largura entre as imagens.
    # Assim, a imagem resultante comportará as duas entradas.
    altura = max(altura_a, altura_b)
    largura = max(largura_a, largura_b)

    # Aplica o padding nas duas imagens para que tenham
    # as mesmas dimensões antes de calcular a diferença.
    imagem_a = aplicar_padding(imagem_a, altura, largura)
    imagem_b = aplicar_padding(imagem_b, altura, largura)

    # --------------------------------------------------------
    # CÁLCULO DA DIFERENÇA
    # --------------------------------------------------------

    # Cria a matriz que armazenará a imagem resultante.
    imagem_resultado = []

    # Percorre todas as linhas das imagens ajustadas.
    for y in range(altura):
        nova_linha = []

        # Percorre todas as colunas.
        for x in range(largura):

            # Obtém os valores dos pixels que ocupam
            # a mesma posição nas duas imagens.
            pixel_a = imagem_a[y][x]
            pixel_b = imagem_b[y][x]

            # Calcula a diferença absoluta entre os pixels.
            # O valor absoluto evita resultados negativos.
            resultado = abs(pixel_a - pixel_b)

            # Arredonda o resultado para um valor inteiro.
            resultado = round(resultado)

            # Limita a intensidade ao intervalo permitido de 0 a 255.
            resultado = max(0, min(255, resultado))

            # Adiciona o pixel calculado à nova linha.
            nova_linha.append(resultado)

        # Adiciona a linha processada à imagem resultante.
        imagem_resultado.append(nova_linha)

    # Retorna a imagem contendo as diferenças entre as entradas.
    return imagem_resultado