def converter_para_cinza(imagem: list) -> list:
    """
    Converte uma imagem colorida para escala de cinza.

    Utiliza a fórmula de luminosidade considerando
    a ordem dos canais BGR da imagem original.

    """

    altura = len(imagem)
    largura = len(imagem[0])

    imagem_cinza = []

    for y in range(altura):
        linha_cinza = []

        for x in range(largura):
            pixel = imagem[y][x]

            if isinstance(pixel, list):
                azul = pixel[0]
                verde = pixel[1]
                vermelho = pixel[2]

                intensidade = (
                    0.114 * azul +
                    0.587 * verde +
                    0.299 * vermelho
                )

            else:
                intensidade = pixel

            intensidade = round(intensidade)

            intensidade = max(0, min(255, intensidade))

            linha_cinza.append(intensidade)

        imagem_cinza.append(linha_cinza)

    return imagem_cinza