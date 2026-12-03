# ============================================================
# CONVERSÃO PARA TONS DE CINZA
# ============================================================

def converter_para_cinza(imagem: list) -> list:
    """
    Converte uma imagem colorida para escala de cinza.

    Utiliza a fórmula de luminosidade considerando
    a ordem dos canais BGR da imagem original.

    """

    # Obtém as dimensões da imagem.
    altura = len(imagem)
    largura = len(imagem[0])

    # Matriz que armazenará a imagem em tons de cinza.
    imagem_cinza = []

    # Percorre todas as linhas da imagem.
    for y in range(altura):
        linha_cinza = []

        # Percorre todas as colunas da imagem.
        for x in range(largura):
            # Obtém o pixel da posição atual.
            pixel = imagem[y][x]

            # Verifica se o pixel possui três canais de cor,
            # indicando que a imagem está no formato colorido.
            if isinstance(pixel, list):

                # Separa os canais na ordem BGR:
                # azul, verde e vermelho.
                azul = pixel[0]
                verde = pixel[1]
                vermelho = pixel[2]

                # Calcula a intensidade em tons de cinza
                # utilizando a fórmula de luminosidade.
                intensidade = (
                    0.114 * azul +
                    0.587 * verde +
                    0.299 * vermelho
                )

            # Se o pixel já for um valor único,
            # considera que ele já está em tons de cinza.
            else:
                intensidade = pixel

            # Arredonda a intensidade calculada para um inteiro.
            intensidade = round(intensidade)

            # Garante que o valor esteja no intervalo de 0 a 255.
            intensidade = max(0, min(255, intensidade))

            # Adiciona a intensidade calculada à nova linha.
            linha_cinza.append(intensidade)

        # Adiciona a linha convertida à imagem resultante.
        imagem_cinza.append(linha_cinza)

    # Retorna a imagem convertida para tons de cinza.
    return imagem_cinza