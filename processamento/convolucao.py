# ============================================================
# FILTROS DE CONVOLUÇÃO
# ============================================================

def aplicar_convolucao(
    imagem: list,
    tipo: str,
    tamanho_mascara: int = 3,
    pesos_mascara: list = None
) -> list:
    """
    Aplica um filtro de convolução em uma imagem em tons de cinza.

    """

    # --------------------------------------------------------
    # VALIDAÇÕES INICIAIS
    # --------------------------------------------------------

    # Verifica se a imagem possui pixels.
    if not imagem or not imagem[0]:
        raise ValueError("A imagem de entrada está vazia.")

    # Verifica se o tipo de filtro informado é válido.
    if tipo not in ("personalizada","media", "mediana", "laplaciano"):
        raise ValueError("Tipo de convolução inválido.")

    # O tamanho da máscara deve ser um número inteiro,
    # ímpar e maior ou igual a 3.
    if (
        not isinstance(tamanho_mascara, int)
        or isinstance(tamanho_mascara, bool)
        or tamanho_mascara < 3
        or tamanho_mascara % 2 == 0
    ):
        raise ValueError(
            "O tamanho da máscara deve ser um número ímpar maior ou igual a 3."
        )

    # O filtro Laplaciano possui máscaras disponíveis apenas
    # nos tamanhos 3x3 e 5x5.
    if tipo == "laplaciano" and tamanho_mascara not in (3, 5):
        raise ValueError(
            "O Laplaciano está disponível apenas para máscaras 3x3 e 5x5."
        )

    # --------------------------------------------------------
    # VALIDAÇÃO DOS PESOS DA MÁSCARA
    # --------------------------------------------------------

    # Verifica os pesos quando o usuário utiliza uma máscara
    # personalizada ou o filtro de média.
    if tipo in ("personalizada", "media"):
        if pesos_mascara is not None:

            # Os pesos precisam ser enviados em formato de lista.
            if not isinstance(pesos_mascara, list):
                raise ValueError("Os pesos da máscara devem ser enviados em uma lista.")

            # A quantidade de pesos deve corresponder ao número
            # total de posições da máscara.
            if len(pesos_mascara) != tamanho_mascara ** 2:
                raise ValueError(
                    "A quantidade de pesos não corresponde ao tamanho da máscara."
                )

            # Verifica se todos os pesos possuem valores numéricos.
            for peso in pesos_mascara:
                if not isinstance(peso, (int, float)) or isinstance(peso, bool):
                    raise ValueError("Todos os pesos devem ser numéricos.")

    # --------------------------------------------------------
    # VALIDAÇÃO DA IMAGEM
    # --------------------------------------------------------

    # Obtém a quantidade de linhas e colunas da imagem.
    altura = len(imagem)
    largura = len(imagem[0])

    # Percorre a imagem para verificar sua estrutura e seus pixels.
    for linha in imagem:
        if len(linha) != largura:
            raise ValueError("A imagem possui linhas com tamanhos diferentes.")

        for pixel in linha:
            # Verifica se os pixels são valores numéricos.
            if not isinstance(pixel, (int, float)) or isinstance(pixel, bool):
                raise ValueError("A imagem deve estar em tons de cinza.")

            # Garante que os pixels estejam no intervalo de 0 a 255.
            if pixel < 0 or pixel > 255:
                raise ValueError("Os pixels devem estar entre 0 e 255.")

    # --------------------------------------------------------
    # PREPARAÇÃO DO PROCESSAMENTO
    # --------------------------------------------------------

    # Calcula o raio da máscara, utilizado para percorrer
    # os pixels vizinhos ao redor de cada posição.
    raio = tamanho_mascara // 2

    # Matriz que armazenará a imagem após a aplicação do filtro.
    imagem_processada = []

    # Percorre todas as linhas da imagem.
    for y in range(altura):
        nova_linha = []

        # Percorre todas as colunas da imagem.
        for x in range(largura):

            # Armazena os valores dos pixels encontrados
            # na região coberta pela máscara.
            valores = []

            # Percorre as posições vizinhas ao pixel atual,
            # considerando o tamanho definido para a máscara.
            for deslocamento_y in range(-raio, raio + 1):
                for deslocamento_x in range(-raio, raio + 1):

                    # Calcula as coordenadas do pixel vizinho.
                    posicao_y = y + deslocamento_y
                    posicao_x = x + deslocamento_x

                    # Nas bordas, repete o pixel mais próximo.
                    # Isso evita acessar posições fora dos limites da imagem.
                    posicao_y = max(0, min(altura - 1, posicao_y))
                    posicao_x = max(0, min(largura - 1, posicao_x))

                    # Adiciona o valor do pixel vizinho à lista.
                    valores.append(imagem[posicao_y][posicao_x])

            # ------------------------------------------------
            # FILTRO DE MÉDIA E MÁSCARA PERSONALIZADA
            # ------------------------------------------------

            if tipo in ("media", "personalizada"):
                # Utiliza os pesos personalizados ou uma máscara preenchida com 1.
                pesos = (
                    pesos_mascara
                    if pesos_mascara is not None
                    else [1] * (tamanho_mascara ** 2)
                )

                # Multiplica cada pixel pelo peso correspondente.
                # Depois, soma todos os resultados das multiplicações.
                resultado = sum(
                    valor * peso
                    for valor, peso in zip(valores, pesos)
                )

                # Na média, divide pela soma dos pesos.
                # Na convolução personalizada, mantém a soma original.
                if tipo == "media":
                    soma_pesos = sum(pesos)

                    # Evita divisão por zero caso a soma dos pesos seja nula.
                    if soma_pesos == 0:
                        raise ValueError(
                            "A soma dos pesos da máscara de média não pode ser zero."
                        )

                    resultado /= soma_pesos

            # ------------------------------------------------
            # FILTRO DE MEDIANA
            # ------------------------------------------------

            elif tipo == "mediana":
                # Organiza os valores dos pixels vizinhos em ordem crescente.
                valores_ordenados = sorted(valores)

                # Calcula a posição central da lista ordenada.
                meio = len(valores_ordenados) // 2

                # Seleciona o valor central, que representa a mediana.
                resultado = valores_ordenados[meio]

            # ------------------------------------------------
            # FILTRO LAPLACIANO
            # ------------------------------------------------

            else:
                # Define a máscara Laplaciana de acordo com
                # o tamanho selecionado pelo usuário.
                if tamanho_mascara == 3:
                    mascara = [
                        [0, -1, 0],
                        [-1, 4, -1],
                        [0, -1, 0]
                    ]
                else:
                    mascara = [
                        [0, 0, -1, 0, 0],
                        [0, -1, -1, -1, 0],
                        [-1, -1, 12, -1, -1],
                        [0, -1, -1, -1, 0],
                        [0, 0, -1, 0, 0]
                    ]

                # Inicializa o resultado e o índice utilizado
                # para percorrer os valores dos pixels vizinhos.
                resultado = 0
                indice = 0

                # Percorre os coeficientes da máscara Laplaciana.
                for linha_mascara in mascara:
                    for coeficiente in linha_mascara:

                        # Multiplica cada pixel pelo coeficiente
                        # correspondente e acumula o resultado.
                        resultado += valores[indice] * coeficiente
                        indice += 1

                # Utiliza o valor absoluto para evitar resultados negativos.
                resultado = abs(resultado)

            # ------------------------------------------------
            # FINALIZAÇÃO DO PIXEL
            # ------------------------------------------------

            # Arredonda o resultado para um número inteiro.
            resultado = round(resultado)

            # Limita a intensidade ao intervalo válido de 0 a 255.
            resultado = max(0, min(255, resultado))

            # Adiciona o pixel processado à nova linha.
            nova_linha.append(resultado)

        # Adiciona a linha processada à imagem de resultado.
        imagem_processada.append(nova_linha)

    # Retorna a imagem após a aplicação do filtro escolhido.
    return imagem_processada