
def aplicar_limiarizacao(imagem, limiar):
    """
    Aplica a limiarização global em uma imagem em tons de cinza.

    Pixels maiores ou iguais ao limiar recebem valor 255 (branco).
    Pixels menores que o limiar recebem valor 0 (preto).

    """

    if not imagem:
        raise ValueError("A imagem de entrada está vazia.")

    if not isinstance(limiar, int) or isinstance(limiar, bool):
        raise ValueError("O limiar deve ser um número inteiro.")

    if limiar < 0 or limiar > 255:
        raise ValueError("O limiar deve estar entre 0 e 255.")

    largura = len(imagem[0])

    if largura == 0:
        raise ValueError("A imagem de entrada não possui pixels.")

    imagem_binaria = []

    for linha in imagem:

        if len(linha) != largura:
            raise ValueError("A imagem possui linhas com tamanhos diferentes.")

        nova_linha = []

        for pixel in linha:

            if not isinstance(pixel, (int, float)):
                raise ValueError("A imagem deve estar em tons de cinza.")

            if pixel >= limiar:
                nova_linha.append(255)
            else:
                nova_linha.append(0)

        imagem_binaria.append(nova_linha)

    return imagem_binaria
