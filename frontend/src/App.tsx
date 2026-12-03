import { useState } from 'react';
import {
  addEdge,
  Background,
  BackgroundVariant,
  Controls,
  Handle,
  MarkerType,
  Position,
  ReactFlow,
  useEdgesState,
  useNodesState,
  BaseEdge,
  getBezierPath,
  type EdgeProps,
  type Connection,
  type Edge,
  type Node,
  type NodeProps,
  type NodeTypes,
  type ReactFlowInstance,
} from '@xyflow/react';

import '@xyflow/react/dist/style.css';

import {
  Cat,
  Image,
  Sun,
  SlidersHorizontal,
  Filter,
  Eye,
  Settings2,
  Search,
  Plus,
  Play,
  Undo2,
  Redo2,
  ZoomIn,
  ZoomOut,
  Maximize,
  MousePointer2,
  Workflow,
  X,
  Info,
  Upload,
  ChevronDown,
  Sparkles,
  Layers,
  Droplets,
  Scan,
  Images,
  Shapes,
  Contrast,
  Save,
} from 'lucide-react';

import './App.css';

// ======================================================
// TIPOS E INTERFACES
// ======================================================

// Tipos de blocos disponíveis no projeto.
type TipoBloco =
  | 'entrada'
  | 'brilho'
  | 'convolucao'
  | 'exibicao'
  | 'cinza'
  | 'segmentacao'
  | 'diferenca'
  | 'morfologia'
  | 'complemento'
  | 'salvar';

// Informações visuais e descritivas de cada bloco.
interface Bloco {
  id: TipoBloco;
  titulo: string;
  descricao: string;
  categoria: string;
  cor: string;
  icone: typeof Image;
}

// Parâmetros individuais de cada bloco do fluxo.
interface ParametrosBloco {
  brilho: number;
  contraste: number;
  limiar: number;

  tipoMascara: string;
  tamanhoMascara: string;
  pesosMascara: number[];

  operacaoMorfologica: string;
  tamanhoElemento: string;
  elementoEstruturante: number[];

  nomeArquivo: string;
}

// Lista de blocos disponíveis na biblioteca.
const blocos: Bloco[] = [
  // ENTRADA
  {
    id: 'entrada',
    titulo: 'Carregar imagem',
    descricao: 'Importar uma imagem PNG',
    categoria: 'Entrada',
    cor: 'azul',
    icone: Image,
  },

  // PROCESSAMENTO
  {
    id: 'cinza',
    titulo: 'Tons de cinza',
    descricao: 'Converter imagem para escala de cinza',
    categoria: 'Conversão',
    cor: 'rosa',
    icone: Droplets,
  },
  {
    id: 'brilho',
    titulo: 'Brilho e contraste',
    descricao: 'Ajustar iluminação da imagem',
    categoria: 'Pontual',
    cor: 'rosa',
    icone: Sun,
  },
  {
    id: 'convolucao',
    titulo: 'Convolução',
    descricao: 'Aplicar uma máscara de convolução',
    categoria: 'Filtragem',
    cor: 'rosa',
    icone: Filter,
  },
  {
    id: 'segmentacao',
    titulo: 'Segmentação',
    descricao: 'Separar regiões da imagem',
    categoria: 'Segmentação',
    cor: 'rosa',
    icone: Scan,
  },
  {
    id: 'diferenca',
    titulo: 'Diferença entre imagens',
    descricao: 'Calcular a diferença entre duas imagens',
    categoria: 'Comparação',
    cor: 'rosa',
    icone: Images,
  },
  {
    id: 'morfologia',
    titulo: 'Morfologia',
    descricao: 'Aplicar operação morfológica',
    categoria: 'Morfologia',
    cor: 'rosa',
    icone: Shapes,
  },
  {
    id: 'complemento',
    titulo: 'Complemento',
    descricao: 'Inverter os valores dos pixels',
    categoria: 'Transformação',
    cor: 'rosa',
    icone: Contrast,
  },

  // SAÍDA
  {
    id: 'exibicao',
    titulo: 'Exibir imagem',
    descricao: 'Visualizar resultado do processamento',
    categoria: 'Saída',
    cor: 'verde',
    icone: Eye,
  },
  {
    id: 'salvar',
    titulo: 'Salvar imagem',
    descricao: 'Salvar imagem resultante em PNG',
    categoria: 'Saída',
    cor: 'verde',
    icone: Save,
  },
];

type NoFluxo = Node<{
  bloco: Bloco;
  imagemBase64?: string | null;
  imagemSaidaBase64?: string | null;
  caminhoImagem?: string | null;
  parametros?: ParametrosBloco;
}, 'bloco'>;


// Cria os parâmetros padrão de um novo bloco.
function criarParametrosIniciais(): ParametrosBloco {
  return {
    brilho: 0,
    contraste: 0,
    limiar: 128,

    tipoMascara: 'media',
    tamanhoMascara: '3',
    pesosMascara: Array(9).fill(1),

    operacaoMorfologica: 'erosao',
    tamanhoElemento: '3',
    elementoEstruturante: Array(9).fill(1),

    nomeArquivo: 'imagem_processada',
  };
}

// ======================================================
// COMPONENTE VISUAL DOS BLOCOS
// ======================================================

function BlocoPersonalizado({ data, selected }: NodeProps<NoFluxo>) {
  const Icone = data.bloco.icone;

  return (
    <div className={`bloco-no ${data.bloco.cor} ${selected ? 'selecionado' : ''}`}>

      {/* Blocos de diferença possuem duas entradas. */}
      {data.bloco.id === 'diferenca' ? (
        <>
          <Handle
            type="target"
            position={Position.Left}
            id="imagem-1"
            className="ponto-fluxo"
            style={{ top: '35%' }}
          />

          <Handle
            type="target"
            position={Position.Left}
            id="imagem-2"
            className="ponto-fluxo"
            style={{ top: '70%' }}
          />
        </>
      ) : (
        <Handle
          type="target"
          position={Position.Left}
          className="ponto-fluxo"
        />
      )}

      {/* Cabeçalho do bloco. */}
      <div className="bloco-no-cabecalho">
        <span className={`bloco-no-icone ${data.bloco.cor}`}>
          <Icone size={19} />
        </span>

        <span className="bloco-no-categoria">
          {data.bloco.categoria}
        </span>

        <span className="bloco-no-tipo">
          BLOCO
        </span>
      </div>

      <strong>{data.bloco.titulo}</strong>

      <span className="bloco-no-descricao">
        {data.bloco.descricao}
      </span>

      {/* Mostra a imagem carregada diretamente no bloco de entrada. */}
      {data.bloco.id === 'entrada' && data.imagemBase64 && (
        <img
          className="bloco-no-imagem"
          src={data.imagemBase64}
          alt="Imagem selecionada"
        />
      )}

      {/* Saída do bloco. */}
      <Handle
        type="source"
        position={Position.Right}
        className="ponto-fluxo"
      />
    </div>
  );
}


// Registro dos tipos de nós utilizados pelo React Flow.
const tiposDeNos: NodeTypes = {
  bloco: BlocoPersonalizado,
};



// ======================================================
// ARESTAS PERSONALIZADAS
// ======================================================

// Desenha conexões curvas entre os blocos.
function ArestaCurva({
  id,
  sourceX,
  sourceY,
  targetX,
  targetY,
  sourcePosition,
  targetPosition,
  markerEnd,
  style,
}: EdgeProps) {

  const [caminho] = getBezierPath({
    sourceX,
    sourceY,
    targetX,
    targetY,
    sourcePosition,
    targetPosition,
    curvature: 0.5,
  });

  return (
    <BaseEdge
      id={id}
      path={caminho}
      markerEnd={markerEnd}
      style={{
        ...style,
        strokeWidth: 2,
        strokeLinecap: 'round',
        strokeLinejoin: 'round',
      }}
    />
  );
}


// ======================================================
// RESPOSTA DA API PYTHON
// ======================================================

// Estrutura dos dados retornados pelo Python.
interface RespostaImagem {
  sucesso: boolean;
  caminho?: string;
  nome?: string;
  imagem?: string;
  altura?: number;
  largura?: number;
  mensagem?: string;
}


// ======================================================
// COMUNICAÇÃO COM PYTHON
// ======================================================

// Define as funções disponíveis na API do PyWebView.
declare global {
  interface Window {
    pywebview?: {
      api: {

        // Abre a janela para selecionar uma imagem.
        selecionar_imagem: () => Promise<RespostaImagem | null>;

        // Lista as imagens PNG disponíveis na pasta do projeto.
        listar_imagens_projeto: () => Promise<{
          sucesso: boolean;
          imagens?: string[];
          mensagem?: string;
        }>;

        // Carrega uma imagem selecionada da pasta do projeto.
        selecionar_imagem_projeto: (
          nome: string
        ) => Promise<RespostaImagem>;

        // Recebe a imagem de entrada e converte para tons de cinza.
        processar_tons_de_cinza: (
          imagemEntrada: string
        ) => Promise<RespostaImagem>;

        // Recebe a imagem de entrada e aplica brilho e contraste.
        processar_brilho_contraste: (
          imagemEntrada: string,
          brilho: number,
          contraste: number
        ) => Promise<RespostaImagem>;

        // Recebe a imagem de entrada e aplica a limiarização.
        processar_segmentacao: (
          imagemEntrada: string,
          limiar: number
        ) => Promise<RespostaImagem>;

        // Recebe a imagem e aplica um filtro de convolução.
        processar_convolucao: (
          imagemEntrada: string,
          tipo: string,
          tamanhoMascara: number,
          pesosMascara?: number[] | null
        ) => Promise<RespostaImagem>;

        // Recebe duas imagens e calcula a diferença absoluta.
        processar_diferenca: (
          imagemA: string,
          imagemB: string
        ) => Promise<RespostaImagem>;

        // Aplica uma operação morfológica na imagem.
        processar_morfologia: (
          imagem: string,
          operacao: string,
          tamanhoMascara: number,
          elementoEstruturante: number[]
        ) => Promise<RespostaImagem>;

        // Aplica o complemento na imagem.
        processar_complemento: (
          imagem: string
        ) => Promise<RespostaImagem>;

        salvar_imagem_api: (
          imagem: string,
          nomeArquivo: string
        ) => Promise<{
          sucesso: boolean;
          caminho?: string;
          nome?: string;
          cancelado?: boolean;
          mensagem?: string;
        }>;
      };
    };
  }
}


// Retorna os pesos utilizados pelo filtro de convolução.
function obterPesosMascara(
  tipo: string,
  tamanho: string
): number[] | null {

  const dimensao = Number(tamanho);

  // A mediana não utiliza uma matriz de pesos.
  if (tipo === 'mediana') {
    return null;
  }

  // Máscara da média: todos os coeficientes são 1.
  if (tipo === 'media') {
    return Array(dimensao * dimensao).fill(1);
  }

  if (tipo === 'personalizada') {
    return Array(dimensao * dimensao).fill(1);
  }

  // Máscara Laplaciana 3x3.
  if (tipo === 'laplaciano' && dimensao === 3) {
    return [
      0, -1, 0,
      -1, 4, -1,
      0, -1, 0,
    ];
  }

  // Máscara Laplaciana 5x5.
  if (tipo === 'laplaciano' && dimensao === 5) {
    return [
      0, 0, -1, 0, 0,
      0, -1, -1, -1, 0,
      -1, -1, 12, -1, -1,
      0, -1, -1, -1, 0,
      0, 0, -1, 0, 0,
    ];
  }

  return null;
}



// ======================================================
// COMPONENTE PRINCIPAL
// ======================================================

function App() {

  // ----------------------------------------------------
  // ESTADOS DA APLICAÇÃO
  // ----------------------------------------------------

  const [blocoSelecionado, setBlocoSelecionado] =
    useState<TipoBloco | null>(null);

  // Controla a largura do painel de propriedades.
  const [larguraPainel, setLarguraPainel] = useState(290);

  // Identificador do nó selecionado no workspace.
  const [noSelecionadoId, setNoSelecionadoId] =
    useState<string | null>(null);

  // O fluxo começa vazio. Os blocos serão adicionados pela biblioteca.
  const [nos, setNos, aoAlterarNos] =
    useNodesState<NoFluxo>([]);

  const [arestas, setArestas, aoAlterarArestas] =
    useEdgesState<Edge>([]);

  // Instância do React Flow, utilizada para posicionar novos blocos.
  const [instanciaFluxo, setInstanciaFluxo] =
    useState<ReactFlowInstance<NoFluxo, Edge> | null>(null);

  // Guarda a imagem que será exibida na visualização ampliada.
  const [imagemExibicao, setImagemExibicao] = useState<{
    imagem: string;
    titulo: string;
  } | null>(null);

  // Guarda uma imagem para cada bloco Exibir do fluxo.
  const [imagensExibicao, setImagensExibicao] = useState<
    Record<string, string>
  >({});

  // Controla a abertura da galeria com todas as imagens.
  const [mostrarGaleria, setMostrarGaleria] = useState(false);

  // Armazena os nomes das imagens disponíveis no projeto.
  const [imagensProjeto, setImagensProjeto] = useState<string[]>([]);

  // Controla a exibição da lista de imagens do projeto.
  const [mostrarImagensProjeto, setMostrarImagensProjeto] = useState(false);

  // ----------------------------------------------------
  // BLOCO E IMAGEM SELECIONADOS
  // ----------------------------------------------------

  // Recupera as informações do bloco selecionado.
  const blocoAtual = blocos.find(
    (bloco) => bloco.id === blocoSelecionado
  );

  // Recupera o nó selecionado no workspace.
  const noSelecionado = nos.find(
    (no) => no.id === noSelecionadoId
  );

  // Recupera os parâmetros exclusivos do bloco selecionado.
  const parametrosAtuais =
    noSelecionado?.data.parametros ?? criarParametrosIniciais();


  // Atualiza somente os parâmetros do bloco selecionado.
  function atualizarParametrosNo(
    alteracoes: Partial<ParametrosBloco>
  ) {
    if (!noSelecionadoId) return;

    setNos((atuais) =>
      atuais.map((no) =>
        no.id === noSelecionadoId
          ? {
              ...no,
              data: {
                ...no.data,
                parametros: {
                  ...(no.data.parametros ?? criarParametrosIniciais()),
                  ...alteracoes,
                },
              },
            }
          : no
      )
    );
  }

  // Imagem de saída do bloco selecionado.
  const imagemSaidaAtual =
    noSelecionado?.data.imagemSaidaBase64 ??
    (blocoSelecionado === 'entrada'
      ? noSelecionado?.data.imagemBase64
      : null);


  // ----------------------------------------------------
  // IDENTIFICAÇÃO DA IMAGEM DE ENTRADA
  // ----------------------------------------------------

  /*
   * Busca a imagem que chega ao bloco selecionado.
   *
   * Se o bloco anterior for o bloco de entrada,
   * utiliza a imagem carregada nele.
   *
   * Se o bloco anterior for um bloco de processamento,
   * utiliza a imagem de saída produzida por ele.
   *
   * Assim, cada bloco recebe a imagem do bloco
   * imediatamente anterior na conexão.
   */

  function obterImagemDeEntrada(noId: string): string | null {

    // Localiza a conexão que chega ao bloco selecionado.
    const conexoesEntrada = arestas.filter(
      (aresta) => aresta.target === noId
    );

    // Neste momento, os blocos de processamento
    // trabalham com apenas uma imagem de entrada.
    if (conexoesEntrada.length !== 1) {
      return null;
    }

    // Identifica o bloco conectado anteriormente.
    const idBlocoAnterior = conexoesEntrada[0].source;

    const blocoAnterior = nos.find(
      (no) => no.id === idBlocoAnterior
    );

    if (!blocoAnterior) {
      return null;
    }

    // Se for o bloco de entrada, retorna a imagem original.
    if (blocoAnterior.data.bloco.id === 'entrada') {
      return blocoAnterior.data.imagemBase64 ?? null;
    }

    // Para os demais blocos, retorna a imagem processada.
    return blocoAnterior.data.imagemSaidaBase64 ?? null;
  }


  // Tipos de arestas utilizados pelo React Flow.
  const tiposDeAresta = {
    curva: ArestaCurva,
  };


  // ====================================================
  // ADIÇÃO E ORGANIZAÇÃO DOS BLOCOS
  // ====================================================

  // Inicia o arraste de um bloco da biblioteca.
  function iniciarArraste(
    evento: React.DragEvent,
    bloco: Bloco
  ) {
    evento.dataTransfer.setData(
      'application/pse-image',
      bloco.id
    );

    evento.dataTransfer.effectAllowed = 'move';
  }


  // Permite soltar um bloco no workspace.
  function permitirSoltar(evento: React.DragEvent) {
    evento.preventDefault();
    evento.dataTransfer.dropEffect = 'move';
  }


  // Cria um novo bloco no workspace.
  function soltarBloco(evento: React.DragEvent) {
    evento.preventDefault();

    const idBloco = evento.dataTransfer.getData(
      'application/pse-image'
    );

    const bloco = blocos.find(
      (item) => item.id === idBloco
    );

    if (!bloco || !instanciaFluxo) return;

    // Converte a posição do mouse para a posição do fluxo.
    const posicao = instanciaFluxo.screenToFlowPosition({
      x: evento.clientX,
      y: evento.clientY,
    });

    /*
     * Cria o novo nó sem copiar a imagem original.
     *
     * A imagem será recebida do bloco anterior
     * quando o processamento for executado.
     */
    const novoNo: NoFluxo = {
      id: `${bloco.id}-${Date.now()}`,
      type: 'bloco',
      position: posicao,
      data: {
        bloco,
        imagemBase64: null,
        imagemSaidaBase64: null,
        caminhoImagem: null,
        parametros: criarParametrosIniciais(),
      },
    };

    setNos((atuais) => [...atuais, novoNo]);

    // Seleciona automaticamente o bloco recém-criado.
    setBlocoSelecionado(bloco.id);
    setNoSelecionadoId(novoNo.id);
  }


  // ====================================================
  // CARREGAMENTO DE IMAGENS
  // ====================================================

  
  async function selecionarImagem() {

    // Verifica se existe um bloco selecionado.
    if (!noSelecionadoId || blocoSelecionado !== 'entrada') {
      alert('Selecione um bloco Carregar imagem.');
      return;
    }

    if (!window.pywebview) {
      alert(
        'A seleção de imagens está disponível apenas na aplicação desktop.'
      );
      return;
    }

    try {

      // Guarda o identificador do bloco que receberá a imagem.
      const idBlocoEntrada = noSelecionadoId;

      // Solicita ao Python que abra a janela de seleção.
      const resposta =
        await window.pywebview.api.selecionar_imagem();

      // O usuário pode cancelar a seleção.
      if (!resposta) {
        return;
      }

      if (!resposta.sucesso || !resposta.imagem) {
        alert(
          resposta.mensagem ||
          'Não foi possível carregar a imagem.'
        );
        return;
      }

      // Atualiza somente o bloco selecionado.
      setNos((atuais) =>
        atuais.map((no) =>
          no.id === idBlocoEntrada
            ? {
                ...no,
                data: {
                  ...no.data,
                  imagemBase64: resposta.imagem || null,
                  imagemSaidaBase64: null,
                  caminhoImagem: resposta.caminho || null,
                },
              }
            : no
        )
      );

      console.log('Imagem carregada com sucesso!');
      console.log('Nome:', resposta.nome);
      console.log(
        'Dimensões:',
        resposta.largura,
        'x',
        resposta.altura
      );

    } catch (erro) {
      console.error('Erro ao selecionar imagem:', erro);
      alert('Não foi possível selecionar a imagem.');
    }
  }

  // ====================================================
  // IMAGENS DISPONÍVEIS NO PROJETO
  // ====================================================

  // Busca os nomes das imagens disponíveis na pasta do projeto.
  async function listarImagensProjeto() {

    if (!window.pywebview) {
      alert('Este recurso está disponível apenas na aplicação desktop.');
      return;
    }

    try {
      const resposta = await window.pywebview.api.listar_imagens_projeto();

      if (!resposta.sucesso) {
        alert(resposta.mensagem || 'Não foi possível listar as imagens.');
        return;
      }

      setImagensProjeto(resposta.imagens || []);
      setMostrarImagensProjeto(true);

    } catch (erro) {
      console.error('Erro ao listar imagens:', erro);
      alert('Não foi possível acessar as imagens do projeto.');
    }
  }


  // Carrega a imagem escolhida da pasta do projeto.
  async function selecionarImagemProjeto(nome: string) {

    if (!noSelecionadoId || blocoSelecionado !== 'entrada') {
      alert('Selecione um bloco Carregar imagem.');
      return;
    }

    if (!window.pywebview) {
      alert('Este recurso está disponível apenas na aplicação desktop.');
      return;
    }

    try {

      // Guarda o identificador do bloco que receberá a imagem.
      const idBlocoEntrada = noSelecionadoId;

      // Solicita ao Python o carregamento da imagem escolhida.
      const resposta =
        await window.pywebview.api.selecionar_imagem_projeto(nome);

      if (!resposta.sucesso || !resposta.imagem) {
        alert(resposta.mensagem || 'Não foi possível carregar a imagem.');
        return;
      }

      // Atualiza somente o bloco selecionado.
      setNos((atuais) =>
        atuais.map((no) =>
          no.id === idBlocoEntrada
            ? {
                ...no,
                data: {
                  ...no.data,
                  imagemBase64: resposta.imagem || null,
                  imagemSaidaBase64: null,
                  caminhoImagem: resposta.caminho || null,
                },
              }
            : no
        )
      );

      // Fecha a lista após selecionar a imagem.
      setMostrarImagensProjeto(false);

      console.log('Imagem do projeto carregada:', resposta.nome);
      console.log('Dimensões:', resposta.largura, 'x', resposta.altura);

    } catch (erro) {
      console.error('Erro ao carregar imagem do projeto:', erro);
      alert('Não foi possível carregar a imagem selecionada.');
    }
  }

  // ====================================================
  // EXECUÇÃO DO PROCESSAMENTO
  // ====================================================

  async function executarBloco() {

    // Verifica se existe um bloco selecionado.
    if (!noSelecionadoId || !blocoSelecionado) {
      alert(
        'Selecione um bloco no fluxo antes de executar.'
      );
      return;
    }

    // ------------------------------------------------
    // EXIBIÇÃO DA IMAGEM
    // ------------------------------------------------

    if (blocoSelecionado === 'exibicao') {

      const imagemEntrada = obterImagemDeEntrada(noSelecionadoId);

      if (!imagemEntrada) {
        alert(
          'Não foi possível obter a imagem de entrada. ' +
          'Verifique se o bloco anterior está conectado e se já foi executado.'
        );
        return;
      }

      setImagemExibicao({
        imagem: imagemEntrada,
        titulo: 'Visualização da imagem',
      });

      return;
    }

    if (blocoSelecionado === 'salvar') {
      if (!window.pywebview) {
        alert('O salvamento está disponível apenas na aplicação desktop.');
        return;
      }

      const imagemEntrada = obterImagemDeEntrada(noSelecionadoId);

      if (!imagemEntrada) {
        alert('Conecte uma imagem à entrada deste bloco antes de salvar.');
        return;
      }

      try {
        const nome = parametrosAtuais.nomeArquivo.trim() || 'imagem_processada';

        const resposta = await window.pywebview.api.salvar_imagem_api(
          imagemEntrada,
          nome
        );

        if (resposta.cancelado) {
          return;
        }

        if (!resposta.sucesso) {
          alert(resposta.mensagem || 'Não foi possível salvar a imagem.');
          return;
        }

        alert(`Imagem salva com sucesso!\n${resposta.caminho}`);
        return;

      } catch (erro) {
        console.error('Erro ao salvar imagem:', erro);
        alert('Ocorreu um erro ao tentar salvar a imagem.');
        return;
      }
    }

    if (
      blocoSelecionado !== 'cinza' &&
      blocoSelecionado !== 'brilho' &&
      blocoSelecionado !== 'segmentacao' &&
      blocoSelecionado !== 'convolucao' &&
      blocoSelecionado !== 'morfologia' &&
      blocoSelecionado !== 'complemento'
    ) {
      alert(
        'Este bloco ainda não possui processamento implementado.'
      );
      return;
    }

    // Verifica se a aplicação está sendo executada no desktop.
    if (!window.pywebview) {
      alert(
        'O processamento está disponível apenas na aplicação desktop.'
      );
      return;
    }

    /*
     * Recupera a imagem recebida pela conexão.
     *
     * Não utiliza mais diretamente a imagem original:
     * utiliza a saída do bloco conectado anteriormente.
     */
    const imagemEntrada = obterImagemDeEntrada(noSelecionadoId);

    if (!imagemEntrada) {
      alert(
        'Não foi possível obter a imagem de entrada. ' +
        'Verifique se o bloco anterior está conectado e se já foi executado.'
      );
      return;
    }

    try {

      let resposta: RespostaImagem;

      // ------------------------------------------------
      // PROCESSAMENTO DE TONS DE CINZA
      // ------------------------------------------------

      if (blocoSelecionado === 'cinza') {

        // Envia a imagem recebida para o processamento Python.
        resposta =
          await window.pywebview.api.processar_tons_de_cinza(
            imagemEntrada
          );

      }

      
      // ------------------------------------------------
      // PROCESSAMENTO DE BRILHO E CONTRASTE
      // ------------------------------------------------

      else if (blocoSelecionado === 'brilho') {

        resposta =
          await window.pywebview.api.processar_brilho_contraste(
            imagemEntrada,
            parametrosAtuais.brilho,
            parametrosAtuais.contraste
          );

      }

      // ------------------------------------------------
      // PROCESSAMENTO DE CONVOLUÇÃO
      // ------------------------------------------------

      else if (blocoSelecionado === 'convolucao') {

        resposta =
          await window.pywebview.api.processar_convolucao(
            imagemEntrada,
            parametrosAtuais.tipoMascara,
            Number(parametrosAtuais.tamanhoMascara),
            parametrosAtuais.pesosMascara ?? null
          );

      }

      // ------------------------------------------------
      // PROCESSAMENTO DE SEGMENTAÇÃO
      // ------------------------------------------------

      else if (blocoSelecionado === 'segmentacao') {

        resposta =
          await window.pywebview.api.processar_segmentacao(
            imagemEntrada,
            parametrosAtuais.limiar
          );

      }

      // ------------------------------------------------
      // PROCESSAMENTO MORFOLÓGICO
      // ------------------------------------------------

      else if (blocoSelecionado === 'morfologia') {

        resposta = await window.pywebview.api.processar_morfologia(
          imagemEntrada,
          parametrosAtuais.operacaoMorfologica,
          Number(parametrosAtuais.tamanhoElemento),
          parametrosAtuais.elementoEstruturante
        );

      }

      // ------------------------------------------------
      // PROCESSAMENTO DE COMPLEMENTO
      // ------------------------------------------------

      else if (blocoSelecionado === 'complemento') {

        resposta =
          await window.pywebview.api.processar_complemento(
            imagemEntrada
          );

      }

      else {
        alert('Este bloco ainda não possui processamento implementado.');
        return;
      }


      // Verifica se o Python conseguiu processar a imagem.
      if (!resposta.sucesso || !resposta.imagem) {
        alert(
          resposta.mensagem ||
          'Não foi possível processar a imagem.'
        );
        return;
      }

      /*
       * Atualiza o bloco selecionado.
       *
       * imagemBase64:
       * Guarda a imagem recebida do bloco anterior.
       *
       * imagemSaidaBase64:
       * Guarda o resultado produzido pelo processamento.
       */
      setNos((atuais) =>
        atuais.map((no) =>
          no.id === noSelecionadoId
            ? {
                ...no,
                data: {
                  ...no.data,
                  imagemBase64: imagemEntrada,
                  imagemSaidaBase64: resposta.imagem,
                },
              }
            : no
        )
      );

      // Mensagem de sucesso no console.
      console.log(
        blocoSelecionado === 'cinza'
          ? 'Imagem convertida para tons de cinza!'
          : 'Brilho e contraste aplicados com sucesso!'
      );

      console.log(
        'Dimensões:',
        resposta.largura,
        'x',
        resposta.altura
      );

    } catch (erro) {
      console.error(
        'Erro ao executar processamento:',
        erro
      );

      alert(
        'Ocorreu um erro ao processar a imagem.'
      );
    }
  }

    // ====================================================
  // EXECUÇÃO DO FLUXO COMPLETO
  // ====================================================

  async function executarFluxo() {

    if (nos.length === 0) {
      alert('Adicione blocos ao workspace antes de executar o fluxo.');
      return;
    }

    if (!window.pywebview) {
      alert('A execução está disponível apenas na aplicação desktop.');
      return;
    }

    // Limpa as imagens de visualizações da execução anterior.
    setImagensExibicao({});

    /*
     * Organiza os blocos respeitando suas conexões.
     *
     * Um bloco somente será executado depois que
     * todos os blocos conectados a ele forem processados.
     */

    const grauEntrada = new Map<string, number>();
    const proximosBlocos = new Map<string, string[]>();

    nos.forEach((no) => {
      grauEntrada.set(no.id, 0);
      proximosBlocos.set(no.id, []);
    });

    arestas.forEach((aresta) => {
      grauEntrada.set(
        aresta.target,
        (grauEntrada.get(aresta.target) ?? 0) + 1
      );

      proximosBlocos.get(aresta.source)?.push(aresta.target);
    });

    // Os blocos sem entradas são os primeiros da fila.
    const fila = nos
      .filter((no) => grauEntrada.get(no.id) === 0)
      .map((no) => no.id);

    const ordemExecucao: string[] = [];

    // Ordenação topológica dos blocos.
    while (fila.length > 0) {
      const idAtual = fila.shift()!;

      ordemExecucao.push(idAtual);

      const destinos = proximosBlocos.get(idAtual) ?? [];

      destinos.forEach((idDestino) => {
        const novoGrau =
          (grauEntrada.get(idDestino) ?? 0) - 1;

        grauEntrada.set(idDestino, novoGrau);

        if (novoGrau === 0) {
          fila.push(idDestino);
        }
      });
    }

    // Se nem todos os blocos foram ordenados, existe um ciclo.
    if (ordemExecucao.length !== nos.length) {
      alert(
        'Não foi possível executar o fluxo. ' +
        'Verifique se existem conexões formando um ciclo.'
      );
      return;
    }

    /*
     * Guarda temporariamente os resultados.
     *
     * Assim, um bloco consegue utilizar a saída do anterior
     * sem depender da atualização assíncrona do React.
     */
    const resultados = new Map<
      string,
      { entrada: string; saida: string }
    >();

    // Disponibiliza as imagens originais dos blocos de entrada.
    for (const no of nos) {
      if (no.data.bloco.id === 'entrada') {
        if (!no.data.imagemBase64) {
          alert(
            `Selecione uma imagem no bloco "${no.data.bloco.titulo}".`
          );
          return;
        }

        resultados.set(no.id, {
          entrada: no.data.imagemBase64,
          saida: no.data.imagemBase64,
        });
      }
    }

    try {

      // Executa os blocos na ordem determinada pelas conexões.
      for (const idNo of ordemExecucao) {

        const noAtual = nos.find((no) => no.id === idNo);

        if (!noAtual) continue;

        const tipo = noAtual.data.bloco.id;

        // Blocos de entrada apenas disponibilizam a imagem.
        if (tipo === 'entrada') {
          continue;
        }

        
        let resposta: RespostaImagem;
        let imagemEntrada: string;

        // ----------------------------------------------
        // DIFERENÇA (DUAS ENTRADAS)
        // ----------------------------------------------

        if (tipo === 'diferenca') {

          const conexoesEntrada = arestas.filter(
            (aresta) => aresta.target === idNo
          );

          // Identifica as conexões pelos identificadores das entradas.
          const conexaoImagem1 = conexoesEntrada.find(
            (aresta) => aresta.targetHandle === 'imagem-1'
          );

          const conexaoImagem2 = conexoesEntrada.find(
            (aresta) => aresta.targetHandle === 'imagem-2'
          );

          if (
            conexoesEntrada.length !== 2 ||
            !conexaoImagem1 ||
            !conexaoImagem2
          ) {
            alert(
              `O bloco "${noAtual.data.bloco.titulo}" precisa receber duas imagens: uma em cada entrada.`
            );
            return;
          }

          const resultadoImagem1 = resultados.get(
            conexaoImagem1.source
          );

          const resultadoImagem2 = resultados.get(
            conexaoImagem2.source
          );

          if (!resultadoImagem1 || !resultadoImagem2) {
            alert(
              `Não foi possível obter as duas imagens do bloco "${noAtual.data.bloco.titulo}".`
            );
            return;
          }

          imagemEntrada = resultadoImagem1.saida;

          resposta =
            await window.pywebview.api.processar_diferenca(
              resultadoImagem1.saida,
              resultadoImagem2.saida
            );

        }

        // ----------------------------------------------
        // DEMAIS BLOCOS (UMA ENTRADA)
        // ----------------------------------------------

        else {

          const conexoesEntrada = arestas.filter(
            (aresta) => aresta.target === idNo
          );

          if (conexoesEntrada.length !== 1) {
            alert(
              `O bloco "${noAtual.data.bloco.titulo}" precisa ter exatamente uma conexão de entrada.`
            );
            return;
          }

          const idAnterior = conexoesEntrada[0].source;
          const resultadoAnterior = resultados.get(idAnterior);

          if (!resultadoAnterior) {
            alert(
              `Não foi possível obter a imagem anterior ao bloco "${noAtual.data.bloco.titulo}".`
            );
            return;
          }

          imagemEntrada = resultadoAnterior.saida;

          // ----------------------------------------------
          // EXIBIR IMAGEM
          // ----------------------------------------------

          if (tipo === 'exibicao') {

            // Guarda a imagem associada ao ID deste bloco.
            setImagensExibicao((imagensAtuais) => ({
              ...imagensAtuais,
              [idNo]: imagemEntrada,
            }));

            resultados.set(idNo, {
              entrada: imagemEntrada,
              saida: imagemEntrada,
            });

            continue;
          }

          // ----------------------------------------------
          // SALVAR IMAGEM
          // ----------------------------------------------
          if (tipo === 'salvar') {
            const parametros = noAtual.data.parametros ?? criarParametrosIniciais();

            const nome = parametros.nomeArquivo.trim() || 'imagem_processada';

            const respostaSalvar = await window.pywebview.api.salvar_imagem_api(
              imagemEntrada,
              nome
            );

            if (!respostaSalvar.sucesso && !respostaSalvar.cancelado) {
              alert(
                respostaSalvar.mensagem ||
                `Não foi possível salvar a imagem do bloco "${noAtual.data.bloco.titulo}".`
              );
              return;
            }

            // O bloco de salvamento não modifica a imagem.
            // Assim, o fluxo pode continuar normalmente.
            resultados.set(idNo, {
              entrada: imagemEntrada,
              saida: imagemEntrada,
            });

            continue;
          }

          // ----------------------------------------------
          // TONS DE CINZA
          // ----------------------------------------------

          if (tipo === 'cinza') {

            resposta =
              await window.pywebview.api.processar_tons_de_cinza(
                imagemEntrada
              );

          }

          // ----------------------------------------------
          // BRILHO E CONTRASTE
          // ----------------------------------------------

          else if (tipo === 'brilho') {

            const parametros =
              noAtual.data.parametros ?? criarParametrosIniciais();

            resposta =
              await window.pywebview.api.processar_brilho_contraste(
                imagemEntrada,
                parametros.brilho,
                parametros.contraste
              );

          }

          // ----------------------------------------------
          // CONVOLUÇÃO
          // ----------------------------------------------

          else if (tipo === 'convolucao') {

            const parametros =
              noAtual.data.parametros ?? criarParametrosIniciais();

            resposta =
              await window.pywebview.api.processar_convolucao(
                imagemEntrada,
                parametros.tipoMascara,
                Number(parametros.tamanhoMascara),
                parametros.pesosMascara ?? null
              );

          }

          // ----------------------------------------------
          // SEGMENTAÇÃO
          // ----------------------------------------------

          else if (tipo === 'segmentacao') {

            const parametros =
              noAtual.data.parametros ?? criarParametrosIniciais();

            resposta =
              await window.pywebview.api.processar_segmentacao(
                imagemEntrada,
                parametros.limiar
              );

          }

          // ----------------------------------------------
          // MORFOLOGIA
          // ----------------------------------------------

          else if (tipo === 'morfologia') {

            const parametros =
              noAtual.data.parametros ?? criarParametrosIniciais();

            resposta =
              await window.pywebview.api.processar_morfologia(
                imagemEntrada,
                parametros.operacaoMorfologica,
                Number(parametros.tamanhoElemento),
                parametros.elementoEstruturante
              );

          }

          // ----------------------------------------------
          // COMPLEMENTO
          // ----------------------------------------------
          else if (tipo === 'complemento') {
            resposta = await window.pywebview.api.processar_complemento(
              imagemEntrada
            );
          }

          // ----------------------------------------------
          // BLOCOS AINDA NÃO IMPLEMENTADOS
          // ----------------------------------------------

          else {
            alert(
              `O bloco "${noAtual.data.bloco.titulo}" ainda não possui processamento integrado.`
            );
            return;
          }
        }


        if (!resposta.sucesso || !resposta.imagem) {
          alert(
            resposta.mensagem ||
            `Não foi possível executar o bloco "${noAtual.data.bloco.titulo}".`
          );
          return;
        }

        // Guarda a imagem para o próximo bloco.
        resultados.set(idNo, {
          entrada: imagemEntrada,
          saida: resposta.imagem,
        });
      }

      // Atualiza as imagens dos blocos no workspace.
      setNos((atuais) =>
        atuais.map((no) => {
          const resultado = resultados.get(no.id);

          if (!resultado || no.data.bloco.id === 'entrada') {
            return no;
          }

          return {
            ...no,
            data: {
              ...no.data,
              imagemBase64: resultado.entrada,
              imagemSaidaBase64: resultado.saida,
            },
          };
        })
      );

      console.log('Fluxo executado com sucesso!');

      alert('Fluxo executado com sucesso!');

    } catch (erro) {
      console.error('Erro ao executar o fluxo:', erro);
      alert('Ocorreu um erro durante a execução do fluxo.');
    }
  }

  // ====================================================
  // PAINEL DE PROPRIEDADES
  // ====================================================

  function renderizarPropriedades() {

    // Caso nenhum bloco esteja selecionado.
    if (!blocoAtual) {
      return (
        <div className="painel-vazio">

          <div className="icone-vazio">
            <MousePointer2 size={25} />
          </div>

          <h3>Nenhum bloco selecionado</h3>

          <p>
            Selecione um bloco no workspace para visualizar
            e editar suas propriedades.
          </p>

          <div className="dica-selecao">
            <Info size={15} />
            <span>
              Clique em qualquer bloco para começar.
            </span>
          </div>

        </div>
      );
    }

    // Define as propriedades de acordo com o bloco selecionado.
    switch (blocoSelecionado) {

      // ------------------------------------------------
      // TONS DE CINZA
      // ------------------------------------------------

      case 'cinza':
        return (
          <div className="conteudo-propriedades">

            <div className="grupo-parametro">
              <label>Operação</label>

              <div className="informacao-formato">
                <Droplets size={17} />
                Conversão para escala de cinza
              </div>
            </div>

            {/* Imagem recebida do bloco anterior. */}
            <div className="grupo-parametro">
              <label>Imagem de entrada</label>

              {noSelecionado?.data.imagemBase64 ? (
                <img
                  className="imagem-previa-propriedades"
                  src={noSelecionado.data.imagemBase64}
                  alt="Imagem original"
                />
              ) : (
                <div className="previsao-vazia">
                  <Image size={26} />
                  <span>
                    Aguardando imagem de entrada
                  </span>
                </div>
              )}
            </div>

            {/* Resultado produzido pelo bloco. */}
            <div className="grupo-parametro">
              <label>Imagem de saída</label>

              {noSelecionado?.data.imagemSaidaBase64 ? (
                <img
                  className="imagem-previa-propriedades"
                  src={noSelecionado.data.imagemSaidaBase64}
                  alt="Imagem convertida para tons de cinza"
                />
              ) : (
                <div className="previsao-vazia">
                  <Image size={26} />
                  <span>
                    Aguardando processamento
                  </span>
                </div>
              )}
            </div>

            <div className="dica-parametro">
              <Info size={16} />
              <span>
                Converte a imagem colorida em uma imagem
                representada por diferentes intensidades de cinza.
              </span>
            </div>

          </div>
        );


      // ------------------------------------------------
      // DIFERENÇA ENTRE IMAGENS
      // ------------------------------------------------

      case 'diferenca':
        return (
          <div className="conteudo-propriedades">

            <div className="grupo-parametro">
              <label>Operação</label>

              <div className="informacao-formato">
                <Images size={17} />
                Diferença absoluta entre imagens
              </div>
            </div>

            <div className="grupo-parametro">
              <label>Imagem de entrada 1</label>

              <div className="informacao-formato">
                <Image size={17} />
                Primeira imagem conectada ao bloco
              </div>
            </div>

            <div className="grupo-parametro">
              <label>Imagem de entrada 2</label>

              <div className="informacao-formato">
                <Image size={17} />
                Segunda imagem conectada ao bloco
              </div>
            </div>

            <div className="grupo-parametro">
              <label>Imagem de saída</label>

              <div className="informacao-formato">
                Imagem resultante da diferença
              </div>
            </div>

            <div className="dica-parametro">
              <Info size={16} />
              <span>
                Calcula a diferença absoluta entre os pixels
                correspondentes das duas imagens. As imagens
                devem possuir as mesmas dimensões.
              </span>
            </div>

          </div>
        );


      // ------------------------------------------------
      // MORFOLOGIA
      // ------------------------------------------------

      case 'morfologia':
        return (
          <div className="conteudo-propriedades">

            <div className="grupo-parametro">
              <label>Operação morfológica</label>

              <select
                value={parametrosAtuais.operacaoMorfologica}
                onChange={(e) =>
                  atualizarParametrosNo({ operacaoMorfologica: e.target.value })
                }
              >
                <option value="erosao">Erosão</option>
                <option value="dilatacao">Dilatação</option>
                <option value="abertura">Abertura</option>
                <option value="fechamento">Fechamento</option>
              </select>
            </div>

            <div className="grupo-parametro">
              <label>Elemento estruturante</label>

              <select
                value={parametrosAtuais.tamanhoElemento}
                onChange={(e) => {
                  const novoTamanho = Number(e.target.value);

                  atualizarParametrosNo({
                    tamanhoElemento: e.target.value,
                    elementoEstruturante: Array(novoTamanho * novoTamanho).fill(1),
                  });
                }}
              >
                <option value="3">3 × 3</option>
                <option value="5">5 × 5</option>
                <option value="7">7 × 7</option>
              </select>
            </div>

            <div className="grupo-parametro">
              <label>Máscara do elemento estruturante</label>

              <div
                className="grade-mascara"
                style={{
                  gridTemplateColumns:
                    `repeat(${Number(parametrosAtuais.tamanhoElemento)}, 1fr)`,
                }}
              >
                {Array.from(
                  { length: Number(parametrosAtuais.tamanhoElemento) ** 2 },
                  (_, i) => (
                    <button
                      key={i}
                      type="button"
                      className={`celula-mascara ${
                        parametrosAtuais.elementoEstruturante[i] === 1
                          ? 'ativa'
                          : 'inativa'
                      }`}
                      onClick={() => {
                        const novo = [
                          ...parametrosAtuais.elementoEstruturante,
                        ];

                        novo[i] = novo[i] === 1 ? 0 : 1;

                        atualizarParametrosNo({
                          elementoEstruturante: novo,
                        });
                      }}
                    >
                      {parametrosAtuais.elementoEstruturante[i] ?? 1}
                    </button>
                  )
                )}
              </div>

              <small>
                Clique nas células para alternar entre 0 e 1.
              </small>
            </div>

            <div className="grupo-parametro">
              <label>Imagem de entrada</label>

              <div className="informacao-formato">
                <Image size={17} />
                Imagem binária
              </div>
            </div>

            <div className="grupo-parametro">
              <label>Imagem de saída</label>

              <div className="informacao-formato">
                <Shapes size={17} />
                Imagem processada
              </div>
            </div>

            <div className="dica-parametro">
              <Info size={16} />

              <span>
                {parametrosAtuais.operacaoMorfologica === 'erosao' &&
                  'A erosão reduz as regiões brancas da imagem.'}

                {parametrosAtuais.operacaoMorfologica === 'dilatacao' &&
                  'A dilatação expande as regiões brancas da imagem.'}

                {parametrosAtuais.operacaoMorfologica === 'abertura' &&
                  'A abertura realiza erosão seguida de dilatação.'}

                {parametrosAtuais.operacaoMorfologica === 'fechamento' &&
                  'O fechamento realiza dilatação seguida de erosão.'}
              </span>
            </div>

          </div>
        );


      // ------------------------------------------------
      // COMPLEMENTO
      // ------------------------------------------------

      case 'complemento':
        return (
          <div className="conteudo-propriedades">

            <div className="grupo-parametro">
              <label>Operação</label>

              <div className="informacao-formato">
                <Contrast size={17} />
                Complemento da imagem
              </div>
            </div>

            <div className="grupo-parametro">
              <label>Imagem de entrada</label>

              <div className="informacao-formato">
                <Image size={17} />
                Imagem recebida do bloco anterior
              </div>
            </div>

            <div className="grupo-parametro">
              <label>Imagem de saída</label>

              <div className="informacao-formato">
                Imagem complementar
              </div>
            </div>

            <div className="dica-parametro">
              <Info size={16} />

              <span>
                Inverte a intensidade dos pixels da imagem,
                produzindo seu negativo.
              </span>
            </div>

          </div>
        );


      // ------------------------------------------------
      // SEGMENTAÇÃO
      // ------------------------------------------------

      case 'segmentacao':
        return (
          <div className="conteudo-propriedades">

            <div className="grupo-parametro">
              <label>Técnica de segmentação</label>

              <div className="informacao-formato">
                <Scan size={17} />
                Limiarização
              </div>
            </div>

            <div className="grupo-parametro">

              <div className="linha-parametro">
                <label>Valor do limiar</label>
                <span className="valor-parametro">
                  {parametrosAtuais.limiar}
                </span>
              </div>

              <input
                type="range"
                min="0"
                max="255"
                value={parametrosAtuais.limiar}
                onChange={(e) =>
                  atualizarParametrosNo({ limiar: Number(e.target.value) })
                }
              />

              <div className="limites-range">
                <span>0</span>
                <span>128</span>
                <span>255</span>
              </div>

            </div>

            <div className="grupo-parametro">
              <label>Tipo de saída</label>

              <div className="informacao-formato">
                Imagem binária (preto e branco)
              </div>
            </div>

            <div className="grupo-parametro">
              <label>Imagem de entrada</label>

              <div className="informacao-formato">
                <Image size={17} />
                Imagem em tons de cinza
              </div>
            </div>

            <div className="grupo-parametro">
              <label>Imagem de saída</label>

              <div className="informacao-formato">
                <Contrast size={17} />
                Imagem segmentada
              </div>
            </div>

            <div className="dica-parametro">
              <Info size={16} />

              <span>
                Pixels com intensidade maior ou igual ao limiar
                serão brancos. Os demais serão pretos.
              </span>
            </div>

          </div>
        );


      // ------------------------------------------------
      // ENTRADA
      // ------------------------------------------------

      case 'entrada':
        return (
          <div className="conteudo-propriedades">

            <div className="grupo-parametro">
              <label>Imagem de entrada</label>

              {/* Seleção de uma imagem do computador. */}
              <button
                className="botao-upload"
                onClick={selecionarImagem}
              >
                <Upload size={19} />
                <span>Selecionar do computador</span>
              </button>

              {/* Seleção de uma imagem incluída no projeto. */}
              <button
                className="botao-upload"
                onClick={listarImagensProjeto}
              >
                <Images size={19} />
                <span>Imagens do projeto</span>
              </button>

              {/* Lista de imagens disponíveis. */}
              {mostrarImagensProjeto && (
                <div className="lista-imagens-projeto">

                  <strong>Imagens disponíveis</strong>

                  {imagensProjeto.length > 0 ? (
                    imagensProjeto.map((nome) => (
                      <button
                        key={nome}
                        className="item-imagem-projeto"
                        onClick={() => selecionarImagemProjeto(nome)}
                      >
                        <Image size={16} />
                        <span>{nome}</span>
                      </button>
                    ))
                  ) : (
                    <small>Nenhuma imagem PNG encontrada.</small>
                  )}

                  <button
                    className="botao-fechar-lista"
                    onClick={() => setMostrarImagensProjeto(false)}
                  >
                    Fechar lista
                  </button>

                </div>
              )}

              <small>
                {noSelecionado?.data.caminhoImagem
                  ? noSelecionado.data.caminhoImagem.split(/[\\/]/).pop()
                  : 'Nenhuma imagem selecionada'}
              </small>
            </div>

            <div className="grupo-parametro">
              <label>Formato aceito</label>

              <div className="informacao-formato">
                <Image size={17} />
                PNG
              </div>
            </div>

            <div className="grupo-parametro">
              <label>Conversão</label>

              <div className="informacao-formato">
                Escala de cinza
              </div>
            </div>

          </div>
        );


      // ------------------------------------------------
      // SALVAR IMAGEM
      // ------------------------------------------------

      case 'salvar':
        return (
          <div className="conteudo-propriedades">

            <div className="grupo-parametro">
              <label>Nome do arquivo</label>

              <input
                className="campo-nome-arquivo"
                type="text"
                placeholder="imagem_processada"
                value={parametrosAtuais.nomeArquivo}
                onChange={(evento) =>
                  atualizarParametrosNo({
                    nomeArquivo: evento.target.value,
                  })
                }
              />
            </div>

            <div className="grupo-parametro">
              <label>Formato de saída</label>

              <div className="informacao-formato">
                <Image size={17} />
                PNG
              </div>
            </div>

            <button
              className="botao-salvar-imagem"
              onClick={executarBloco}
            >
              <Save size={18} />
              Salvar imagem
            </button>

            <div className="grupo-parametro">
              <label>Imagem de entrada</label>

              <div className="informacao-formato">
                <Image size={17} />
                Imagem recebida do bloco anterior
              </div>
            </div>

            <div className="dica-parametro">
              <Info size={16} />

              <span>
                A imagem processada será salva em formato PNG
                com o nome definido acima.
              </span>
            </div>

          </div>
        );


      // ------------------------------------------------
      // BRILHO E CONTRASTE
      // ------------------------------------------------

      case 'brilho':
        return (
          <div className="conteudo-propriedades">

            {/* Imagem recebida do bloco anterior. */}
            <div className="grupo-parametro">
              <label>Imagem de entrada</label>

              {noSelecionado?.data.imagemBase64 ? (
                <img
                  src={noSelecionado.data.imagemBase64}
                  alt="Imagem original"
                  className="imagem-previa-propriedades"
                />
              ) : (
                <div className="imagem-placeholder">
                  Nenhuma imagem de entrada
                </div>
              )}
            </div>

            {/* Controle de brilho. */}
            <div className="grupo-parametro">

              <div className="linha-parametro">
                <label>Intensidade do brilho</label>

                <span className="valor-parametro">
                  {parametrosAtuais.brilho}
                </span>
              </div>

              <input
                type="range"
                min="-255"
                max="255"
                value={parametrosAtuais.brilho}
                onChange={(e) =>
                  atualizarParametrosNo({ brilho: Number(e.target.value) })
                }
              />

              <div className="limites-range">
                <span>-255</span>
                <span>0</span>
                <span>+255</span>
              </div>

            </div>

            {/* Controle de contraste. */}
            <div className="grupo-parametro">

              <div className="linha-parametro">
                <label>Contraste</label>

                <span className="valor-parametro">
                  {parametrosAtuais.contraste}
                </span>
              </div>

              <input
                type="range"
                min="-100"
                max="100"
                value={parametrosAtuais.contraste}
                onChange={(e) =>
                  atualizarParametrosNo({ contraste: Number(e.target.value) })
                }
              />

              <div className="limites-range">
                <span>-100</span>
                <span>0</span>
                <span>+100</span>
              </div>

            </div>

            {/* Imagem produzida pelo processamento. */}
            <div className="grupo-parametro">
              <label>Imagem de saída</label>

              {noSelecionado?.data.imagemSaidaBase64 ? (
                <img
                  src={noSelecionado.data.imagemSaidaBase64}
                  alt="Imagem com brilho e contraste ajustados"
                  className="imagem-previa-propriedades"
                />
              ) : (
                <div className="imagem-placeholder">
                  Execute o processamento para visualizar o resultado
                </div>
              )}
            </div>

            <div className="dica-parametro">
              <Info size={16} />

              <span>
                Os ajustes são aplicados individualmente aos canais RGB da imagem.
              </span>
            </div>

          </div>
        );


      // ------------------------------------------------
      // CONVOLUÇÃO
      // ------------------------------------------------

      
      case 'convolucao': {
        const pesosMascara = obterPesosMascara(
          parametrosAtuais.tipoMascara,
          parametrosAtuais.tamanhoMascara
        );

        const pesosExibidos =
          parametrosAtuais.tipoMascara === 'media' ||
          parametrosAtuais.tipoMascara === 'personalizada'
            ? parametrosAtuais.pesosMascara ??
              obterPesosMascara(
                parametrosAtuais.tipoMascara,
                parametrosAtuais.tamanhoMascara
              )
            : pesosMascara;

        const tamanho = Number(parametrosAtuais.tamanhoMascara);

        return (
          <div className="conteudo-propriedades">

            <div className="grupo-parametro">
              <label>Máscara de convolução</label>

              <select
                value={parametrosAtuais.tipoMascara}
                onChange={(e) => {
                  const novoTipo = e.target.value;

                  atualizarParametrosNo({
                    tipoMascara: novoTipo,
                    ...(novoTipo === 'media' && {
                      pesosMascara: Array(
                        Number(parametrosAtuais.tamanhoMascara) ** 2
                      ).fill(1),
                    }),
                  });
                }}
              >
                <option value="personalizada">Personalizada</option>
                <option value="media">Média</option>
                <option value="mediana">Mediana</option>
                <option value="laplaciano">Laplaciano</option>
              </select>
            </div>

            <div className="grupo-parametro">
              <label>Tamanho da máscara</label>

              <input
                type="number"
                min="3"
                step="2"
                value={parametrosAtuais.tamanhoMascara}
                onChange={(e) => {
                  const novoTamanho = e.target.value;
                  const dimensao = Number(novoTamanho);

                  atualizarParametrosNo({
                    tamanhoMascara: novoTamanho,
                    ...(
                      (parametrosAtuais.tipoMascara === 'media' ||
                        parametrosAtuais.tipoMascara === 'personalizada') &&
                      Number.isInteger(dimensao) &&
                      dimensao >= 3 &&
                      dimensao % 2 !== 0 && {
                        pesosMascara: Array(dimensao ** 2).fill(1),
                      }
                    ),
                  });
                }}
              />
            </div>

            <div className="grupo-parametro">
              <label>
                {pesosMascara
                  ? 'Pesos da máscara'
                  : 'Vizinhança da mediana'}
              </label>

              {pesosExibidos ? (
                <div
                  className="grade-mascara"
                  style={{
                    gridTemplateColumns: `repeat(${tamanho}, minmax(0, 1fr))`,
                  }}
                >
                  {pesosExibidos.map((peso, i) => (
                    <input
                      key={i}
                      type="number"
                      step="any"
                      value={peso}
                      readOnly={
                        parametrosAtuais.tipoMascara !== 'media' &&
                        parametrosAtuais.tipoMascara !== 'personalizada'
                      }
                      className="celula-mascara"
                      title={`Peso ${i + 1}: ${peso}`}
                      onChange={(e) => {
                        const novosPesos = [...pesosExibidos];
                        novosPesos[i] = Number(e.target.value);

                        atualizarParametrosNo({
                          pesosMascara: novosPesos,
                        });
                      }}
                    />
                  ))}
                </div>
              ) : (
                <div className="informacao-formato">
                  <Filter size={17} />
                  Não utiliza pesos. Seleciona o valor central
                  dos pixels vizinhos após ordená-los.
                </div>
              )}

              <small>
                {parametrosAtuais.tipoMascara === 'personalizada' &&
                  'Aplica os pesos definidos sem realizar normalização.'}
                  
                {parametrosAtuais.tipoMascara === 'media' &&
                  'Todos os pixels da vizinhança possuem peso 1.'}

                {parametrosAtuais.tipoMascara === 'mediana' &&
                  `Considera ${tamanho * tamanho} pixels vizinhos.`}

                {parametrosAtuais.tipoMascara === 'laplaciano' &&
                  'Coeficientes utilizados para realçar as bordas da imagem.'}
              </small>
            </div>

          </div>
        );
      }



      // ------------------------------------------------
      // EXIBIÇÃO
      // ------------------------------------------------


      case 'exibicao': {
        // Recupera a imagem associada ao bloco selecionado.
        const imagemDoBloco = noSelecionadoId
          ? imagensExibicao[noSelecionadoId]
          : undefined;

        return (
          <div className="conteudo-propriedades">

            <div className="grupo-parametro">
              <label>Visualização</label>

              <div className="informacao-formato">
                <Eye size={17} />
                Tons de cinza
              </div>
            </div>

            <div className="grupo-parametro">
              <label>Imagem processada</label>

              <button
                className="botao-visualizar-imagem"
                disabled={!imagemDoBloco}
                onClick={() => {
                  if (!imagemDoBloco) {
                    return;
                  }

                  setImagemExibicao({
                    imagem: imagemDoBloco,
                    titulo: 'Imagem processada',
                  });
                }}
              >
                <Eye size={18} />
                Visualizar imagem
              </button>

              {!imagemDoBloco && (
                <span className="descricao-parametro">
                  Execute o fluxo para disponibilizar a imagem.
                </span>
              )}
            </div>

          </div>
        );
      }


      default:
        return null;
    }
  }


  // ====================================================
  // INTERFACE PRINCIPAL
  // ====================================================

  return (
    <div className="aplicacao">

      {/* =================================================
          CABEÇALHO
      ================================================= */}

      <header className="cabecalho">

        <div className="marca">
          <div className="marca-icone">
            <Cat size={25} strokeWidth={2.2} />
          </div>

          <div className="marca-texto">
            <h1>PSE-Image</h1>
            <span>IMAGE PROCESSING STUDIO</span>
          </div>
        </div>

        <div className="cabecalho-centro">
          <div className="status-projeto">
            <span className="status-ponto" />
            Projeto sem título
            <ChevronDown size={15} />
          </div>

          <span className="separador" />

          <span className="status-salvo">
            Todas as alterações salvas
          </span>
        </div>

        <div className="cabecalho-acoes">

          <button
            className="botao-icone"
            title="Configurações"
          >
            <Settings2 size={19} />
          </button>

          <button
            className="botao-galeria"
            onClick={() => setMostrarGaleria(true)}
            disabled={Object.keys(imagensExibicao).length === 0}
          >
            <Images size={16} />
            Exibir todas as imagens
          </button>

          <button
            className="botao-executar"
            onClick={executarFluxo}
          >
            <Play size={16} fill="currentColor" />
            Executar fluxo
          </button>

        </div>
      </header>


      {/* =================================================
          ÁREA PRINCIPAL
      ================================================= */}

      <main className="conteudo-principal">


        {/* ===============================================
            MENU LATERAL ESQUERDO
        =============================================== */}

        <aside className="menu-lateral">

          <div className="titulo-secao">
            <div>
              <Layers size={17} />
              <span>BIBLIOTECA</span>
            </div>

            <button
              className="botao-pequeno"
              title="Adicionar bloco"
            >
              <Plus size={17} />
            </button>
          </div>


          {/* Campo de busca. */}
          <div className="busca-blocos">
            <Search size={16} />
            <input placeholder="Buscar blocos..." />
          </div>


          {/* Categoria: entrada. */}
          <div className="categoria-blocos">

            <span className="categoria-titulo azul-texto">
              ENTRADA
            </span>

            {blocos
              .filter((b) => b.categoria === 'Entrada')
              .map((bloco) => {
                const Icone = bloco.icone;

                return (
                  <button
                    key={bloco.id}
                    className="item-biblioteca"
                    draggable
                    onDragStart={(evento) =>
                      iniciarArraste(evento, bloco)
                    }
                    onClick={() => {
                      setBlocoSelecionado(bloco.id);
                      setNoSelecionadoId(null);
                    }}
                  >
                    <span className={`item-icone ${bloco.cor}`}>
                      <Icone size={17} />
                    </span>

                    <span>{bloco.titulo}</span>
                  </button>
                );
              })}

          </div>


          {/* Categoria: processamento. */}
          <div className="categoria-blocos">

            <span className="categoria-titulo rosa-texto">
              PROCESSAMENTO
            </span>

            {blocos
              .filter(
                (b) =>
                  b.categoria !== 'Entrada' &&
                  b.categoria !== 'Saída'
              )
              .map((bloco) => {
                const Icone = bloco.icone;

                return (
                  <button
                    key={bloco.id}
                    className="item-biblioteca"
                    draggable
                    onDragStart={(evento) =>
                      iniciarArraste(evento, bloco)
                    }
                    onClick={() => {
                      setBlocoSelecionado(bloco.id);
                      setNoSelecionadoId(null);
                    }}
                  >
                    <span className={`item-icone ${bloco.cor}`}>
                      <Icone size={17} />
                    </span>

                    <span>{bloco.titulo}</span>
                  </button>
                );
              })}

          </div>


          {/* Categoria: saída. */}
          <div className="categoria-blocos">

            <span className="categoria-titulo verde-texto">
              SAÍDA
            </span>

            {blocos
              .filter((b) => b.categoria === 'Saída')
              .map((bloco) => {
                const Icone = bloco.icone;

                return (
                  <button
                    key={bloco.id}
                    className="item-biblioteca"
                    draggable
                    onDragStart={(evento) =>
                      iniciarArraste(evento, bloco)
                    }
                    onClick={() => {
                      setBlocoSelecionado(bloco.id);
                      setNoSelecionadoId(null);
                    }}
                  >
                    <span className={`item-icone ${bloco.cor}`}>
                      <Icone size={17} />
                    </span>

                    <span>{bloco.titulo}</span>
                  </button>
                );
              })}

          </div>


          {/* Rodapé do menu lateral. */}
          <div className="menu-rodape">
            <Sparkles size={16} />
            <span>Organize seu fluxo de imagens</span>
          </div>

        </aside>


        {/* ===============================================
            WORKSPACE
        =============================================== */}

        <section className="workspace">

          {/* Barra de ferramentas. */}
          <div className="barra-workspace">

            <div className="ferramentas">

              <button
                className="ferramenta ativa"
                title="Selecionar"
              >
                <MousePointer2 size={17} />
              </button>

              <button
                className="ferramenta"
                title="Desfazer"
              >
                <Undo2 size={17} />
              </button>

              <button
                className="ferramenta"
                title="Refazer"
              >
                <Redo2 size={17} />
              </button>

            </div>


            <div className="zoom-controles">

              <button
                className="ferramenta"
                title="Diminuir zoom"
              >
                <ZoomOut size={16} />
              </button>

              <span>100%</span>

              <button
                className="ferramenta"
                title="Aumentar zoom"
              >
                <ZoomIn size={16} />
              </button>

              <button
                className="ferramenta"
                title="Centralizar"
              >
                <Maximize size={16} />
              </button>

            </div>

          </div>


          {/* Área de trabalho. */}
          <div className="area-trabalho">

            <div className="workspace-titulo">

              <div>
                <Workflow size={18} />
                <span>Meu fluxo de processamento</span>
              </div>

              <span className="workspace-subtitulo">
                {nos.length}{' '}
                {nos.length === 1
                  ? 'bloco no fluxo'
                  : 'blocos no fluxo'}

                {blocoSelecionado
                  ? ' · 1 selecionado'
                  : ''}
              </span>

            </div>


            {/* Canvas do React Flow. */}
            <div className="fluxo-canvas">

              <ReactFlow
                nodes={nos}
                edges={arestas}
                onInit={setInstanciaFluxo}
                onDragOver={permitirSoltar}
                onDrop={soltarBloco}
                nodeTypes={tiposDeNos}
                edgeTypes={tiposDeAresta}
                onNodesChange={aoAlterarNos}
                onEdgesChange={aoAlterarArestas}

                // Cria conexões entre os blocos.
                onConnect={(conexao: Connection) =>
                  setArestas((atuais) =>
                    addEdge(
                      {
                        ...conexao,
                        type: 'curva',
                        style: {
                          stroke: '#9d82c7',
                          strokeWidth: 2.5,
                          strokeLinecap: 'round',
                        },
                        markerEnd: {
                          type: MarkerType.ArrowClosed,
                          color: '#9d82c7',
                        },
                      },
                      atuais,
                    ),
                  )
                }

                // Seleciona um bloco ao clicar nele.
                onNodeClick={(_, no) => {
                  setBlocoSelecionado(no.data.bloco.id);
                  setNoSelecionadoId(no.id);
                }}

                // Limpa a seleção ao clicar no espaço vazio.
                onPaneClick={() => {
                  setBlocoSelecionado(null);
                  setNoSelecionadoId(null);
                }}

                fitView
                fitViewOptions={{ padding: 0.2 }}
                minZoom={0.25}
                maxZoom={1.5}
                nodesConnectable
                elementsSelectable
                deleteKeyCode={['Backspace', 'Delete']}
                proOptions={{ hideAttribution: true }}
              >

                {/* Fundo pontilhado do workspace. */}
                <Background
                  variant={BackgroundVariant.Dots}
                  gap={22}
                  size={1}
                  color="#373142"
                />

                {/* Controles de zoom. */}
                <Controls showInteractive={false} />

              </ReactFlow>

            </div>


            {/* Dica de utilização. */}
            <div className="dica-workspace">
              <MousePointer2 size={15} />

              Arraste os blocos para organizar. Conecte a saída à direita à entrada à esquerda.
            </div>

          </div>

        </section>


        {/* ===============================================
            PAINEL DIREITO DE PROPRIEDADES
        =============================================== */}

        {blocoAtual?.id === 'convolucao' && (
          <div
            className="divisor-redimensionavel"
            onPointerDown={(evento) => {
              evento.currentTarget.setPointerCapture(evento.pointerId);
            }}
            onPointerMove={(evento) => {
              if (evento.buttons === 1) {
                const novaLargura = window.innerWidth - evento.clientX;

                setLarguraPainel(
                  Math.min(650, Math.max(280, novaLargura))
                );
              }
            }}
          />
        )}

        <aside
          className="painel-propriedades"
          style={
            blocoAtual?.id === 'convolucao'
              ? {
                  width: `${larguraPainel}px`,
                  minWidth: `${larguraPainel}px`,
                }
              : undefined
          }
        >

          <div className="painel-cabecalho">

            <div>
              <SlidersHorizontal size={18} />
              <span>PROPRIEDADES</span>
            </div>

            <button
              className="botao-pequeno"
              title="Fechar painel"
            >
              <X size={16} />
            </button>

          </div>


          {/* Identificação e propriedades do bloco selecionado. */}
          {blocoAtual ? (
            <>

              <div className="painel-bloco-identificacao">

                <div className={`painel-icone ${blocoAtual.cor}`}>
                  {(() => {
                    const Icone = blocoAtual.icone;
                    return <Icone size={22} />;
                  })()}
                </div>

                <div>
                  <h3>{blocoAtual.titulo}</h3>
                  <span>{blocoAtual.categoria}</span>
                </div>

              </div>

              <div className="painel-divisor" />

              <div className="painel-titulo-parametros">
                <h4>Configurações</h4>
                <span>Personalize o bloco</span>
              </div>

              {renderizarPropriedades()}

              {noSelecionado &&
              noSelecionado.data.bloco.id !== 'entrada' &&
              noSelecionado.data.bloco.id !== 'exibicao' && 
              noSelecionado.data.bloco.id !== 'salvar' && (
                <button
                  className="botao-executar-bloco"
                  onClick={executarBloco}
                >
                  <Play size={15} fill="currentColor" />
                  Executar bloco
                </button>
              )}

            </>
          ) : (
            renderizarPropriedades()
          )}


          {/* Prévia de saída dos blocos que ainda não possuem
              uma área específica de imagem no painel. */}
          {blocoAtual &&
            blocoAtual.id !== 'exibicao' &&
            blocoAtual.id !== 'salvar' &&
            blocoAtual.id !== 'cinza' &&
            blocoAtual.id !== 'brilho' && (

              <div className="grupo-parametro grupo-previa-saida">

                <label>Prévia da imagem de saída</label>

                {imagemSaidaAtual ? (
                  <img
                    className="imagem-previa-propriedades"
                    src={imagemSaidaAtual}
                    alt="Imagem de saída do bloco"
                  />
                ) : (
                  <div className="previsao-vazia">
                    <Image size={26} />

                    <span>
                      {noSelecionado
                        ? 'Aguardando processamento'
                        : 'Selecione um bloco no fluxo'}
                    </span>
                  </div>
                )}

                {noSelecionado && (
                  <small>
                    Bloco: {noSelecionado.data.bloco.titulo}
                  </small>
                )}

              </div>

            )}


          {/* Rodapé do painel. */}
          <div className="painel-rodape">
            <Info size={15} />

            <span>
              As configurações serão aplicadas ao executar o fluxo.
            </span>
          </div>

        </aside>

      </main>

      {/* =================================================
          GALERIA DE IMAGENS
      ================================================= */}

      {mostrarGaleria && (
        <div className="modal-exibicao">

          <div className="modal-galeria-conteudo">

            <div className="modal-exibicao-cabecalho">
              <div>
                <Images size={20} />
                <span>Imagens do processamento</span>
              </div>

              <button
                className="modal-exibicao-fechar"
                onClick={() => setMostrarGaleria(false)}
                title="Fechar galeria"
              >
                <X size={21} />
              </button>
            </div>

            <div className="galeria-imagens">

              {Object.entries(imagensExibicao).map(([id, imagem], indice) => {

                const arestaEntrada = arestas.find(
                  (aresta) => aresta.target === id
                );

                const blocoOrigem = nos.find(
                  (item) => item.id === arestaEntrada?.source
                );

                return (
                  <div className="item-galeria" key={id}>

                    <span className="titulo-galeria">
                      {blocoOrigem?.data.bloco.titulo || `Imagem ${indice + 1}`}
                    </span>

                    <img
                      src={imagem}
                      alt={`Imagem ${indice + 1}`}
                    />

                  </div>
                );
              })}

            </div>

            <div className="modal-exibicao-rodape">
              {Object.keys(imagensExibicao).length} imagem(ns) disponíveis
            </div>

          </div>

        </div>
      )}

      {/* =================================================
          JANELA DE VISUALIZAÇÃO DA IMAGEM
      ================================================= */}

      {imagemExibicao && (
        <div className="modal-exibicao">

          <div className="modal-exibicao-conteudo">

            <div className="modal-exibicao-cabecalho">
              <div>
                <Eye size={20} />
                <span>{imagemExibicao.titulo}</span>
              </div>

              <button
                className="modal-exibicao-fechar"
                onClick={() => setImagemExibicao(null)}
                title="Fechar visualização"
              >
                <X size={21} />
              </button>
            </div>

            <div className="modal-exibicao-imagem">
              <img
                src={imagemExibicao.imagem}
                alt="Imagem processada ampliada"
              />
            </div>

            <div className="modal-exibicao-rodape">
              Visualização da imagem processada
            </div>

          </div>

        </div>
      )}

      {/* =================================================
          RODAPÉ
      ================================================= */}

      <footer className="rodape">

        <div>
          <span className="rodape-ponto" />

          PSE-Image

          <span className="rodape-separador">
            |
          </span>

          Ambiente local
        </div>

        <span>
          Processamento e Análise de Imagens
        </span>

      </footer>

    </div>
  );
}

export default App;