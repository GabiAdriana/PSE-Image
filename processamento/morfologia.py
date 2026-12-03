# ============================================================
# FUNÇÃO AUXILIAR DE EROSÃO E DILATAÇÃO
# ============================================================

def _aplicar_erosao_ou_dilatacao(imagem: list, operacao: str, elemento_estruturante: list) -> list:
    """
    Aplica erosão ou dilatação usando o elemento estruturante informado.
    """

    # Obtém as dimensões da imagem e da máscara.
    altura = len(imagem)
    largura = len(imagem[0])
    tamanho_mascara = len(elemento_estruturante)

    # Calcula o raio da máscara para percorrer os pixels vizinhos.
    raio = tamanho_mascara // 2

    # Matriz que armazenará a imagem processada.
    imagem_resultado = []

    # Percorre todas as linhas da imagem.
    for y in range(altura):
        nova_linha = []

        # Percorre todas as colunas da imagem.
        for x in range(largura):
            # Armazena os pixels considerados pelo elemento estruturante.
            valores = []

            # Percorre as posições da vizinhança do pixel atual.
            for deslocamento_y in range(-raio, raio + 1):
                for deslocamento_x in range(-raio, raio + 1):

                    # Identifica a posição correspondente na máscara.
                    linha_mascara = deslocamento_y + raio
                    coluna_mascara = deslocamento_x + raio

                    # Ignora as posições marcadas com zero,
                    # pois elas não participam da operação morfológica.
                    if elemento_estruturante[linha_mascara][coluna_mascara] == 0:
                        continue

                    # Calcula as coordenadas do pixel vizinho na imagem.
                    posicao_y = y + deslocamento_y
                    posicao_x = x + deslocamento_x

                    # Repete o pixel mais próximo nas bordas,
                    # evitando acessar posições fora da imagem.
                    posicao_y = max(0, min(altura - 1, posicao_y))
                    posicao_x = max(0, min(largura - 1, posicao_x))

                    # Adiciona o valor do pixel à lista de vizinhos considerados.
                    valores.append(imagem[posicao_y][posicao_x])

            # Na erosão, seleciona o menor valor da vizinhança.
            # Na dilatação, seleciona o maior valor da vizinhança.
            if operacao == "erosao":
                resultado = min(valores)
            else:
                resultado = max(valores)

            # Adiciona o pixel processado à nova linha.
            nova_linha.append(resultado)

        # Adiciona a linha processada à imagem resultante.
        imagem_resultado.append(nova_linha)

    # Retorna a imagem após a operação morfológica.
    return imagem_resultado


# ============================================================
# OPERAÇÕES MORFOLÓGICAS
# ============================================================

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

    # --------------------------------------------------------
    # VALIDAÇÕES INICIAIS
    # --------------------------------------------------------

    # Verifica se a imagem possui pixels.
    if not imagem or not imagem[0]:
        raise ValueError("A imagem de entrada está vazia.")

    # Verifica se a operação informada é válida.
    if operacao not in ("erosao", "dilatacao", "abertura", "fechamento"):
        raise ValueError("Operação morfológica inválida.")

    # Permite apenas os tamanhos de máscara disponíveis no projeto.
    if tamanho_mascara not in (3, 5, 7):
        raise ValueError("O tamanho da máscara deve ser 3, 5 ou 7.")

    # --------------------------------------------------------
    # VALIDAÇÃO DOS PIXELS DA IMAGEM
    # --------------------------------------------------------

    # Obtém a largura da imagem.
    largura = len(imagem[0])

    # Verifica se todas as linhas possuem a mesma largura
    # e se os pixels estão dentro do intervalo permitido.
    for linha in imagem:
        if len(linha) != largura:
            raise ValueError("A imagem possui linhas com tamanhos diferentes.")

        for pixel in linha:
            # Verifica se os pixels são valores numéricos.
            if not isinstance(pixel, (int, float)) or isinstance(pixel, bool):
                raise ValueError("A imagem deve estar em tons de cinza.")

            # Garante que os pixels estejam entre 0 e 255.
            if pixel < 0 or pixel > 255:
                raise ValueError("Os pixels devem estar entre 0 e 255.")

    # --------------------------------------------------------
    # DEFINIÇÃO DO ELEMENTO ESTRUTURANTE
    # --------------------------------------------------------

    # Se nenhuma máscara for informada, utiliza uma máscara completa,
    # preenchida com 1 em todas as posições.
    if elemento_estruturante is None:
        elemento_estruturante = [
            [1 for _ in range(tamanho_mascara)]
            for _ in range(tamanho_mascara)
        ]

    # Verifica se a quantidade de linhas corresponde ao tamanho escolhido.
    if len(elemento_estruturante) != tamanho_mascara:
        raise ValueError("A máscara possui dimensões inválidas.")

    # Verifica a largura e os valores de cada linha da máscara.
    for linha in elemento_estruturante:
        if len(linha) != tamanho_mascara:
            raise ValueError("A máscara possui dimensões inválidas.")

        # O elemento estruturante deve conter somente 0 ou 1.
        for valor in linha:
            if not isinstance(valor, int) or isinstance(valor, bool) or valor not in (0, 1):
                raise ValueError("A máscara deve conter apenas valores 0 ou 1.")

    # Impede uma máscara sem nenhuma posição ativa.
    # É necessário que pelo menos uma posição participe do processamento.
    if not any(
        valor == 1
        for linha in elemento_estruturante
        for valor in linha
    ):
        raise ValueError("O elemento estruturante deve possuir pelo menos uma posição ativa.")

    # --------------------------------------------------------
    # EXECUÇÃO DAS OPERAÇÕES MORFOLÓGICAS
    # --------------------------------------------------------

    # EROSÃO:
    # Aplica a função auxiliar selecionando o menor valor
    # entre os pixels considerados pelo elemento estruturante.
    if operacao == "erosao":
        return _aplicar_erosao_ou_dilatacao(
            imagem, "erosao", elemento_estruturante
        )

    # DILATAÇÃO:
    # Aplica a função auxiliar selecionando o maior valor
    # entre os pixels considerados pelo elemento estruturante.
    if operacao == "dilatacao":
        return _aplicar_erosao_ou_dilatacao(
            imagem, "dilatacao", elemento_estruturante
        )

    # ABERTURA:
    # Primeiro realiza a erosão e, em seguida,
    # aplica a dilatação sobre o resultado intermediário.
    if operacao == "abertura":
        imagem_intermediaria = _aplicar_erosao_ou_dilatacao(
            imagem, "erosao", elemento_estruturante
        )

        return _aplicar_erosao_ou_dilatacao(
            imagem_intermediaria, "dilatacao", elemento_estruturante
        )

    # FECHAMENTO:
    # Primeiro realiza a dilatação e, em seguida,
    # aplica a erosão sobre o resultado intermediário.
    imagem_intermediaria = _aplicar_erosao_ou_dilatacao(
        imagem, "dilatacao", elemento_estruturante
    )

    return _aplicar_erosao_ou_dilatacao(
        imagem_intermediaria, "erosao", elemento_estruturante
    )