# PSE-Image

### Ambiente visual para processamento digital de imagens por blocos

O **PSE-Image** é uma aplicação desktop desenvolvida como projeto acadêmico da disciplina de Processamento e Análise de Imagens, do curso de Engenharia de Computação da PUC Minas.

A ferramenta permite construir fluxos de processamento digital de imagens por meio de blocos interconectados visualmente. Cada bloco representa uma operação, permitindo que o usuário organize, configure e execute diferentes etapas de processamento sem precisar escrever código.

O projeto tem como objetivo aplicar conceitos de processamento digital de imagens de maneira prática, visual e didática.

---

## 1. Funcionalidades

O PSE-Image disponibiliza diferentes blocos de processamento que podem ser organizados e conectados em um fluxo visual.

### Entrada de imagem
- Carregamento de imagens no formato PNG.
- Possibilidade de utilizar mais de uma imagem no mesmo fluxo.
- Cada bloco de entrada mantém sua própria imagem.

### Conversão para tons de cinza
- Conversão de imagens coloridas para escala de cinza.
- Disponibilização da imagem convertida para as próximas etapas do fluxo.

### Ajuste de brilho e contraste
- Alteração do brilho da imagem.
- Ajuste do contraste por meio de parâmetros configuráveis.

### Convolução
Aplicação de operações baseadas em máscaras configuráveis.

Operações disponíveis:
- Média;
- Mediana;
- Laplaciano;
- Máscara personalizada.

Permite configurar o tamanho da máscara e editar individualmente seus pesos, conforme a operação selecionada.

### Segmentação
- Segmentação por limiarização global.
- Definição do valor de limiar pelo usuário.

### Diferença entre imagens
- Comparação entre duas imagens.
- Geração de uma imagem resultante a partir da diferença absoluta entre os pixels correspondentes.

### Operações morfológicas
Aplicação de operações morfológicas com elemento estruturante configurável.

Operações disponíveis:
- Erosão;
- Dilatação;
- Abertura;
- Fechamento.

### Complemento
- Geração do complemento da imagem, invertendo seus valores de intensidade.

### Exibição
- Visualização das imagens resultantes durante o fluxo de processamento.
- Acompanhamento dos resultados das operações.

### Salvamento
- Salvamento da imagem processada no formato PNG.
- Escolha do local e do nome do arquivo de saída.

---

## 2. Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Backend e implementação dos algoritmos |
| React | Construção da interface gráfica |
| TypeScript | Tipagem e organização do frontend |
| Vite | Compilação do frontend |
| React Flow (`@xyflow/react`) | Criação e gerenciamento do fluxo visual |
| Lucide React | Ícones da interface |
| pywebview | Integração entre frontend e backend desktop |
| NumPy | Manipulação de matrizes e operações numéricas |
| OpenCV | Leitura e gravação de imagens |
| PyInstaller | Geração do executável para Windows |

**Observação:** os algoritmos de processamento de imagens foram implementados manualmente em Python. O OpenCV é utilizado para operações de entrada e saída de imagens, não para substituir a implementação dos algoritmos.

---

## 3. Organização do projeto

A estrutura geral está organizada da seguinte maneira:

```text
PSE-Image/
│
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   └── ...
│   ├── public/
│   ├── package.json
│   └── ...
│
├── processamento/
│   ├── carregar_imagem.py
│   ├── salvar_imagem.py
│   ├── tons_de_cinza.py
│   ├── brilho_contraste.py
│   ├── convolucao.py
│   ├── segmentacao.py
│   ├── diferenca.py
│   ├── morfologia.py
│   └── complemento.py
│
├── main.py
├── requirements.txt
└── README.md
```

A pasta `frontend/` contém a interface gráfica e a implementação do ambiente visual de blocos.

A pasta `processamento/` reúne os algoritmos responsáveis pelas operações realizadas sobre as imagens.

O arquivo `main.py` realiza a integração entre o frontend e o backend, inicializando a aplicação desktop por meio do pywebview.

---

## 4. Como executar pelo código-fonte

### Pré-requisitos

Para executar o projeto em ambiente de desenvolvimento, é necessário possuir:

- Python 3.13 ou versão compatível;
- Node.js e npm;
- Git (opcional, para clonar o repositório).

### 4.1. Obter o projeto

Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta do projeto:

```bash
cd PSE-Image
```

### 4.2. Criar o ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```powershell
.venv\Scripts\activate
```

### 4.3. Instalar as dependências Python

```bash
python -m pip install -r requirements.txt
```

### 4.4. Instalar as dependências do frontend

```powershell
cd frontend
npm install
```

Retorne à pasta principal:

```powershell
cd ..
```

### 4.5. Executar a aplicação

Na pasta principal do projeto, com o ambiente virtual ativado, execute:

```powershell
python -m pip install -r requirements.txt
```

Em seguida:

```powershell
cd frontend
npm run build
cd ..
```

Inicie a aplicação:

```powershell
python main.py
```

A aplicação abrirá em uma janela desktop. O frontend compilado será carregado localmente pelo pywebview, sem necessidade de iniciar um servidor web.

---

## 5. Executável para Windows

O projeto pode ser empacotado como uma aplicação desktop utilizando o PyInstaller.

### 5.1. Instalar o PyInstaller

Com o ambiente virtual ativado:

```powershell
python -m pip install pyinstaller
```

### 5.2. Compilar o frontend

Na pasta principal do projeto:

```powershell
cd frontend
npm run build
cd ..
```

### 5.3. Gerar o executável

Execute:

```powershell
python -m PyInstaller --noconfirm --clean --windowed --name PSE-Image --add-data "frontend/dist;frontend/dist" --collect-all webview main.py
```

Após a conclusão, os arquivos gerados estarão disponíveis na pasta:

```text
dist/
```

O executável principal será encontrado em:

```text
dist/PSE-Image/PSE-Image.exe
```

A pasta completa `dist/PSE-Image/` deve ser mantida, pois contém os arquivos necessários para a execução da aplicação.

**Importante:** para distribuir o programa, compartilhe a pasta completa do executável, preferencialmente compactada em ZIP, e não apenas o arquivo `.exe`.

---

## 6. Como utilizar

### 6.1. Construção do fluxo

A interface apresenta uma área de trabalho na qual os blocos podem ser adicionados e conectados.

O usuário organiza os blocos de acordo com a sequência de operações desejada. As conexões representam o caminho percorrido pela imagem durante o processamento.

### 6.2. Configuração dos blocos

Ao selecionar um bloco, suas propriedades são apresentadas na área correspondente da interface.

Os parâmetros disponíveis dependem da operação escolhida. É possível configurar brilho, contraste, limiar de segmentação, dimensões e pesos de máscaras, operações morfológicas e elementos estruturantes.

### 6.3. Execução do processamento

Após organizar e configurar o fluxo, o usuário pode executar o processamento e acompanhar as imagens resultantes.

Para operações que exigem imagens em escala de cinza, utilize o bloco **Tons de cinza** antes da operação correspondente.

Para a operação de diferença, são necessárias duas imagens de entrada.

### 6.4. Exibição e salvamento

Os blocos de exibição permitem visualizar os resultados obtidos durante o processamento.

O bloco de salvamento permite exportar a imagem resultante no formato PNG, escolhendo o local e o nome do arquivo.

---

## 7. Implementação dos algoritmos

Os algoritmos foram desenvolvidos manualmente, utilizando operações sobre matrizes e manipulação dos valores dos pixels.

Entre os conceitos aplicados estão:

- Conversão de imagens coloridas para tons de cinza;
- Transformações pontuais de intensidade;
- Vizinhanças e máscaras de convolução;
- Ordenação de valores para o filtro de mediana;
- Aplicação de operadores Laplacianos;
- Limiarização para segmentação;
- Comparação entre imagens;
- Operações morfológicas;
- Inversão de intensidade para cálculo do complemento.

Essa abordagem permite compreender e demonstrar o funcionamento interno das operações, sem depender de funções prontas de processamento de imagens.

---

## 8. Considerações técnicas

- O PSE-Image foi desenvolvido para execução local em ambiente desktop Windows.
- A comunicação entre a interface e os algoritmos Python é realizada por meio do pywebview.
- As imagens são transferidas entre as camadas da aplicação utilizando representação Base64.
- Os fluxos são organizados visualmente por meio de blocos e conexões.
- O processamento é realizado em Python, enquanto o frontend é responsável pela interação e apresentação visual.
- As imagens utilizadas como entrada não precisam estar dentro da pasta do executável. O usuário pode selecioná-las diretamente pelo explorador de arquivos.
- Os resultados processados podem ser salvos em qualquer local escolhido pelo usuário.

---

## 9. Objetivo acadêmico

O desenvolvimento do PSE-Image teve como objetivo aplicar, de forma prática, os conceitos estudados na disciplina de Processamento e Análise de Imagens.

Além da implementação dos algoritmos, o projeto explora a construção de uma interface gráfica baseada em fluxos visuais, permitindo que diferentes operações sejam combinadas em uma sequência de processamento.

A proposta é tornar o processamento digital de imagens mais acessível, visual e didático, facilitando a experimentação e a compreensão dos resultados.

---

## 10. Autoria

Projeto desenvolvido individualmente como trabalho acadêmico da disciplina de **Processamento e Análise de Imagens**, no curso de **Engenharia de Computação da PUC Minas**.

**Projeto:** PSE-Image  
**Linguagens principais:** Python e TypeScript  
**Ano:** 2026