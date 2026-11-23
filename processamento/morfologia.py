
def _aplicar_erosao_ou_dilatacao(imagem: list, operacao: str, elemento_estruturante: list) -> list:
    """
    Aplica erosão ou dilatação usando o elemento estruturante informado.
    """

    altura = len(imagem)
    largura = len(imagem[0])
    tamanho_mascara = len(elemento_estruturante)
    raio = tamanho_mascara // 2

    imagem_resultado = []

    for y in range(altura):
        nova_linha = []

        for x in range(largura):
            valores = []

            for deslocamento_y in range(-raio, raio + 1):
                for deslocamento_x in range(-raio, raio + 1):

                    linha_mascara = deslocamento_y + raio
                    coluna_mascara = deslocamento_x + raio

                    # Ignora as posições marcadas com zero.
                    if elemento_estruturante[linha_mascara][coluna_mascara] == 0:
                        continue

                    posicao_y = y + deslocamento_y
                    posicao_x = x + deslocamento_x

                    # Repete o pixel mais próximo nas bordas.
                    posicao_y = max(0, min(altura - 1, posicao_y))
                    posicao_x = max(0, min(largura - 1, posicao_x))

                    valores.append(imagem[posicao_y][posicao_x])

            if operacao == "erosao":
                resultado = min(valores)
            else:
                resultado = max(valores)

            nova_linha.append(resultado)

        imagem_resultado.append(nova_linha)

    return imagem_resultado


def aplicar_morfologia(
    imagem: list,
    operacao: str,
    tamanho_mascara: int = 3,
    elemento_estruturante: list = None
) -> list:
    """
    Aplica uma operação morfológica em uma imagem em tons de cinza.

    Operações disponíveis:
    - erosao
    - dilatacao
    - abertura
    - fechamento
    """

    if not imagem or not imagem[0]:
        raise ValueError("A imagem de entrada está vazia.")

    if operacao not in ("erosao", "dilatacao", "abertura", "fechamento"):
        raise ValueError("Operação morfológica inválida.")

    if tamanho_mascara not in (3, 5, 7):
        raise ValueError("O tamanho da máscara deve ser 3, 5 ou 7.")

    largura = len(imagem[0])

    for linha in imagem:
        if len(linha) != largura:
            raise ValueError("A imagem possui linhas com tamanhos diferentes.")

        for pixel in linha:
            if not isinstance(pixel, (int, float)) or isinstance(pixel, bool):
                raise ValueError("A imagem deve estar em tons de cinza.")

            if pixel < 0 or pixel > 255:
                raise ValueError("Os pixels devem estar entre 0 e 255.")

    # Se nenhuma máscara for informada, utiliza uma máscara completa.
    if elemento_estruturante is None:
        elemento_estruturante = [
            [1 for _ in range(tamanho_mascara)]
            for _ in range(tamanho_mascara)
        ]

    # Valida as dimensões do elemento estruturante.
    if len(elemento_estruturante) != tamanho_mascara:
        raise ValueError("A máscara possui dimensões inválidas.")

    for linha in elemento_estruturante:
        if len(linha) != tamanho_mascara:
            raise ValueError("A máscara possui dimensões inválidas.")

        for valor in linha:
            if not isinstance(valor, int) or isinstance(valor, bool) or valor not in (0, 1):
                raise ValueError("A máscara deve conter apenas valores 0 ou 1.")

    # Impede uma máscara sem nenhuma posição ativa.
    if not any(
        valor == 1
        for linha in elemento_estruturante
        for valor in linha
    ):
        raise ValueError("O elemento estruturante deve possuir pelo menos uma posição ativa.")

    if operacao == "erosao":
        return _aplicar_erosao_ou_dilatacao(
            imagem, "erosao", elemento_estruturante
        )

    if operacao == "dilatacao":
        return _aplicar_erosao_ou_dilatacao(
            imagem, "dilatacao", elemento_estruturante
        )

    if operacao == "abertura":
        imagem_intermediaria = _aplicar_erosao_ou_dilatacao(
            imagem, "erosao", elemento_estruturante
        )

        return _aplicar_erosao_ou_dilatacao(
            imagem_intermediaria, "dilatacao", elemento_estruturante
        )

    imagem_intermediaria = _aplicar_erosao_ou_dilatacao(
        imagem, "dilatacao", elemento_estruturante
    )

    return _aplicar_erosao_ou_dilatacao(
        imagem_intermediaria, "erosao", elemento_estruturante
    )
