# ============================================================
# COMPLEMENTO DA IMAGEM
# ============================================================

def aplicar_complemento(imagem: list) -> list:
    """
    Aplica o complemento em uma imagem em tons de cinza.

    Cada pixel é invertido utilizando a fórmula:
    pixel_resultado = 255 - pixel_original.
    """

    # Verifica se a imagem está vazia ou não possui pixels.
    if not imagem or not imagem[0]:
        raise ValueError("A imagem de entrada está vazia.")

    # Obtém a quantidade de colunas da imagem.
    largura = len(imagem[0])

    # Lista que armazenará a imagem após a aplicação do complemento.
    imagem_resultado = []

    # Percorre todas as linhas da imagem original.
    for linha in imagem:

        # Verifica se todas as linhas possuem a mesma largura.
        if len(linha) != largura:
            raise ValueError("A imagem possui linhas com tamanhos diferentes.")

        # Armazena os pixels da linha após o processamento.
        nova_linha = []

        # Percorre individualmente os pixels da linha.
        for pixel in linha:

            # Verifica se o pixel é numérico e não é um valor booleano.
            if not isinstance(pixel, (int, float)) or isinstance(pixel, bool):
                raise ValueError("A imagem deve estar em tons de cinza.")

            # Garante que o valor do pixel esteja no intervalo permitido.
            if pixel < 0 or pixel > 255:
                raise ValueError("Os pixels devem estar entre 0 e 255.")

            # Calcula o complemento do pixel, invertendo sua intensidade.
            # Pixels claros tornam-se escuros e pixels escuros tornam-se claros.
            novo_pixel = 255 - pixel

            # Adiciona o pixel invertido à nova linha.
            nova_linha.append(novo_pixel)

        # Adiciona a linha processada à imagem de resultado.
        imagem_resultado.append(nova_linha)

    # Retorna a imagem com todos os pixels invertidos.
    return imagem_resultado