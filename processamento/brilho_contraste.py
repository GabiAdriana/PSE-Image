def aplicar_brilho_contraste(imagem: list, brilho: int = 0, contraste: int = 0) -> list:
    """
    Ajusta o brilho e o contraste de uma imagem.

    O brilho adiciona ou reduz intensidade dos pixels.
    O contraste modifica a diferença entre pixels claros e escuros.

    """

    fator_contraste = (100 + contraste) / 100

    imagem_processada = []

    for y in range(len(imagem)):
        linha_processada = []

        for x in range(len(imagem[y])):
            pixel = imagem[y][x]

            if isinstance(pixel, list):
                pixel_processado = []

                for canal in pixel:
                    novo_valor = (
                        (canal - 128) * fator_contraste
                        + 128
                        + brilho
                    )

                    novo_valor = round(novo_valor)
                    novo_valor = max(0, min(255, novo_valor))

                    pixel_processado.append(novo_valor)

                linha_processada.append(pixel_processado)

            else:
                novo_valor = (
                    (pixel - 128) * fator_contraste
                    + 128
                    + brilho
                )

                novo_valor = round(novo_valor)
                novo_valor = max(0, min(255, novo_valor))

                linha_processada.append(novo_valor)

        imagem_processada.append(linha_processada)

    return imagem_processada