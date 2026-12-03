
def aplicar_convolucao(
    imagem: list,
    tipo: str,
    tamanho_mascara: int = 3,
    pesos_mascara: list = None
) -> list:
    """
    Aplica um filtro de convolução em uma imagem em tons de cinza.

    """

    if not imagem or not imagem[0]:
        raise ValueError("A imagem de entrada está vazia.")

    if tipo not in ("personalizada","media", "mediana", "laplaciano"):
        raise ValueError("Tipo de convolução inválido.")

    if (
        not isinstance(tamanho_mascara, int)
        or isinstance(tamanho_mascara, bool)
        or tamanho_mascara < 3
        or tamanho_mascara % 2 == 0
    ):
        raise ValueError(
            "O tamanho da máscara deve ser um número ímpar maior ou igual a 3."
        )

    if tipo == "laplaciano" and tamanho_mascara not in (3, 5):
        raise ValueError(
            "O Laplaciano está disponível apenas para máscaras 3x3 e 5x5."
        )

    # Valida os pesos personalizados da máscara.
    if tipo == ("personalizada", "media"):
        if pesos_mascara is not None:
            if len(pesos_mascara) != tamanho_mascara ** 2:
                raise ValueError(
                    "A quantidade de pesos não corresponde ao tamanho da máscara."
                )

            for peso in pesos_mascara:
                if not isinstance(peso, (int, float)) or isinstance(peso, bool):
                    raise ValueError("Todos os pesos devem ser numéricos.")

    altura = len(imagem)
    largura = len(imagem[0])

    for linha in imagem:
        if len(linha) != largura:
            raise ValueError("A imagem possui linhas com tamanhos diferentes.")

        for pixel in linha:
            if not isinstance(pixel, (int, float)) or isinstance(pixel, bool):
                raise ValueError("A imagem deve estar em tons de cinza.")

            if pixel < 0 or pixel > 255:
                raise ValueError("Os pixels devem estar entre 0 e 255.")

    raio = tamanho_mascara // 2
    imagem_processada = []

    for y in range(altura):
        nova_linha = []

        for x in range(largura):

            valores = []

            for deslocamento_y in range(-raio, raio + 1):
                for deslocamento_x in range(-raio, raio + 1):

                    posicao_y = y + deslocamento_y
                    posicao_x = x + deslocamento_x

                    # Nas bordas, repete o pixel mais próximo.
                    posicao_y = max(0, min(altura - 1, posicao_y))
                    posicao_x = max(0, min(largura - 1, posicao_x))

                    valores.append(imagem[posicao_y][posicao_x])

            if tipo in ("media", "personalizada"):
                # print("PESOS RECEBIDOS:", pesos_mascara)
                # Utiliza os pesos personalizados ou uma máscara preenchida com 1.
                pesos = (
                    pesos_mascara
                    if pesos_mascara is not None
                    else [1] * (tamanho_mascara ** 2)
                )

                # Multiplica cada pixel pelo peso correspondente.
                resultado = sum(
                    valor * peso
                    for valor, peso in zip(valores, pesos)
                )

                # Na média, divide pela soma dos pesos.
                # Na convolução personalizada, mantém a soma original.
                if tipo == "media":
                    soma_pesos = sum(pesos)

                    if soma_pesos != 0:
                        resultado /= soma_pesos

            elif tipo == "mediana":
                valores_ordenados = sorted(valores)
                meio = len(valores_ordenados) // 2
                resultado = valores_ordenados[meio]

            else:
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

                resultado = 0
                indice = 0

                for linha_mascara in mascara:
                    for coeficiente in linha_mascara:
                        resultado += valores[indice] * coeficiente
                        indice += 1

                resultado = abs(resultado)

            resultado = round(resultado)
            resultado = max(0, min(255, resultado))

            nova_linha.append(resultado)

        imagem_processada.append(nova_linha)

    print("PESOS RECEBIDOS:", pesos_mascara)
    print("PIXEL EXEMPLO ORIGINAL:", imagem[100][100])
    print("PIXEL EXEMPLO PROCESSADO:", imagem_processada[100][100])
    print("IMAGENS IGUAIS:", imagem == imagem_processada)

    diferencas = [
        abs(imagem[y][x] - imagem_processada[y][x])
        for y in range(altura)
        for x in range(largura)
    ]

    print("PIXELS MODIFICADOS:", sum(valor != 0 for valor in diferencas))
    print("DIFERENÇA MÉDIA:", sum(diferencas) / len(diferencas))
    print("MAIOR DIFERENÇA:", max(diferencas))

    return imagem_processada
