# ============================================================
# LIMIARIZAÇÃO GLOBAL
# ============================================================

def aplicar_limiarizacao(imagem, limiar):
    """
    Aplica a limiarização global em uma imagem em tons de cinza.

    Pixels maiores ou iguais ao limiar recebem valor 255 (branco).
    Pixels menores que o limiar recebem valor 0 (preto).

    """

    # Verifica se a imagem de entrada está vazia.
    if not imagem:
        raise ValueError("A imagem de entrada está vazia.")

    # Verifica se o limiar é um número inteiro.
    if not isinstance(limiar, int) or isinstance(limiar, bool):
        raise ValueError("O limiar deve ser um número inteiro.")

    # Garante que o limiar esteja dentro do intervalo de intensidade dos pixels.
    if limiar < 0 or limiar > 255:
        raise ValueError("O limiar deve estar entre 0 e 255.")

    # Obtém a quantidade de colunas da imagem.
    largura = len(imagem[0])

    # Verifica se a imagem possui pixels.
    if largura == 0:
        raise ValueError("A imagem de entrada não possui pixels.")

    # Matriz que armazenará a imagem após a segmentação.
    imagem_binaria = []

    # Percorre todas as linhas da imagem.
    for linha in imagem:

        # Verifica se todas as linhas possuem a mesma largura.
        if len(linha) != largura:
            raise ValueError("A imagem possui linhas com tamanhos diferentes.")

        # Armazena os pixels da linha após a limiarização.
        nova_linha = []

        # Percorre os pixels da linha atual.
        for pixel in linha:

            # Verifica se o pixel possui um valor numérico.
            if not isinstance(pixel, (int, float)):
                raise ValueError("A imagem deve estar em tons de cinza.")

            # Compara a intensidade do pixel com o limiar.
            # Pixels maiores ou iguais ao limiar tornam-se brancos.
            if pixel >= limiar:
                nova_linha.append(255)

            # Pixels abaixo do limiar tornam-se pretos.
            else:
                nova_linha.append(0)

        # Adiciona a linha binarizada à imagem resultante.
        imagem_binaria.append(nova_linha)

    # Retorna a imagem segmentada.
    return imagem_binaria