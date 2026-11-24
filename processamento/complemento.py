
def aplicar_complemento(imagem: list) -> list:
    """
    Aplica o complemento em uma imagem em tons de cinza.

    Cada pixel é invertido utilizando a fórmula:
    pixel_resultado = 255 - pixel_original.
    """

    if not imagem or not imagem[0]:
        raise ValueError("A imagem de entrada está vazia.")

    largura = len(imagem[0])

    imagem_resultado = []

    for linha in imagem:

        if len(linha) != largura:
            raise ValueError("A imagem possui linhas com tamanhos diferentes.")

        nova_linha = []

        for pixel in linha:

            if not isinstance(pixel, (int, float)) or isinstance(pixel, bool):
                raise ValueError("A imagem deve estar em tons de cinza.")

            if pixel < 0 or pixel > 255:
                raise ValueError("Os pixels devem estar entre 0 e 255.")

            novo_pixel = 255 - pixel

            nova_linha.append(novo_pixel)

        imagem_resultado.append(nova_linha)

    return imagem_resultado
