# Distopia - Simulação Multi-Agente com LLM

Experimento de evolução de ideias distópicas através de agentes de IA interagindo entre si, testando limites e explorando cenários alternativos.

## 📋 Descrição

Sistema de simulação que cria múltiplos agentes de IA com papéis distintos (Interrogador, Analista, Roteirista, Arquiteto) que interagem em loop sobre temas distópicos. Os agentes:

- Comunicam-se entre si de forma autônoma
- Mantêm memória das interações recentes
- Geram resumos periódicos dos pontos sensíveis
- Evoluem a discussão através de múltiplas rodadas

## 🎭 Tipos de Agentes

- **Interrogador**: Faz perguntas diretas sobre erros e decisões
- **Analista**: Avalia riscos e pontos sensíveis, propõe mitigações
- **Roteirista/Diretor**: Cria cenas alternativas de sci-fi, explora variações dramáticas
- **Arquiteto do Novo Mundo**: Projeta modelos hipotéticos de organização social/econômica

## 🚀 Configuração

### Pré-requisitos

- Python 3.8+
- Conda (recomendado)
- Chave de API do Google Gemini

### Instalação

1. Clone o repositório:
```bash
git clone <seu-repo>
cd Distopia
```

2. Crie e ative o ambiente conda:
```bash
conda create -n distopia python=3.10
conda activate distopia
```

3. Instale as dependências:
```bash
pip install google-genai
```

4. Configure a chave da API no ambiente conda:
```bash
conda env config vars set GEMINI_API_KEY="sua_chave_aqui"
conda deactivate
conda activate distopia
```

5. Verifique a configuração:
```bash
echo $GEMINI_API_KEY
```

## ⚙️ Configurações

Ajuste os parâmetros no início do `main.py`:

```python
MODEL = "gemini-2.5-flash"   # modelo da LLM
ROUNDS = 8                   # número de rodadas de interação
SUMMARY_INTERVAL = 2         # intervalo para resumos (a cada N rodadas)
MULTIPLY = 2                 # multiplicador de agentes (1=original, 2=duplicar, etc)
MAX_HISTORY = 6              # tamanho da memória de cada agente
DELAY = 0.5                  # pausa entre requisições (segundos)
```

## 🎮 Uso

Execute a simulação:

```bash
python main.py
```

### Teste Rápido

Para validar sem gastar muitos tokens, ajuste temporariamente:

```python
ROUNDS = 1
MULTIPLY = 1
```

## 📊 Saída

O script imprime:

- Apresentação inicial de cada agente
- Trocas de mensagens entre agentes a cada rodada
- Resumos periódicos dos pontos sensíveis
- Mensagem final de conclusão

Exemplo:
```
[Interrogador_1 inicial] Sou o Interrogador...
=== RODADA 1 ===
Interrogador_1 -> Analista_2: Que falhas você identifica...
Analista_2 -> Interrogador_1: Os principais riscos são...
--- SUMÁRIO (rodada 2) ---
[Resumo por Interrogador_1] 1. Controle centralizado...
```

## 🔧 Solução de Problemas

### Erro: "GEMINI_API_KEY não encontrada"
- Verifique: `echo $GEMINI_API_KEY`
- Reative o conda env: `conda deactivate && conda activate distopia`

### Erro de limite de taxa (rate limit)
- Aumente o `DELAY` (ex: 1.0 ou 2.0)
- Reduza `ROUNDS` ou `MULTIPLY`

### AttributeError no response.text
- O código usa `extract_text()` para compatibilidade com diferentes versões do SDK
- Se persistir, atualize: `pip install --upgrade google-genai`

## 📁 Estrutura

```
Distopia/
├── main.py          # script principal da simulação
├── .env             # (opcional) arquivo de variáveis de ambiente
├── .gitignore       # ignora .env e outros arquivos sensíveis
└── README.md        # este arquivo
```

## ⚠️ Avisos

- Este é um **experimento de simulação** - não executa ações reais
- Consuma créditos de API conforme uso (ajuste ROUNDS/MULTIPLY)
- Mantenha `.env` fora do controle de versão (adicione ao `.gitignore`)

## 🛠️ Próximos Passos

- [ ] Salvar logs de conversas em JSON
- [ ] Interface web para visualização
- [ ] Mais papéis de agentes (Filósofo, Economista, Cientista)
- [ ] Análise de sentimento/polarização nas respostas
- [ ] Suporte para modelos locais (Ollama, LM Studio)

## 📄 Licença

MIT

## 🤝 Contribuições

Issues e pull requests são bem-vindos!