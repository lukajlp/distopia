from google import genai
import time
import random
from copy import deepcopy

# Configurações
MODEL = "gemini-2.5-flash"   # escolha do modelo
ROUNDS = 8                   # quantas iterações de comunicação
SUMMARY_INTERVAL = 2         # a cada N rodadas, pede resumo
MULTIPLY = 2                 # duplicar/triplicar agentes (1 = original)
MAX_HISTORY = 6              # quantas mensagens manter na memória por agente
DELAY = 0.5                  # pausa entre requisições para evitar flood

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client()

def extract_text(resp):
    # tenta extrair texto de diferentes formatos de resposta do SDK
    try:
        return getattr(resp, "text")
    except Exception:
        pass
    try:
        outputs = getattr(resp, "outputs", None)
        if outputs:
            # formato comum: outputs[0].content[0].text
            first = outputs[0]
            if hasattr(first, "content"):
                cont = first.content
                if isinstance(cont, (list, tuple)) and len(cont) and hasattr(cont[0], "text"):
                    return cont[0].text
                if isinstance(cont, str):
                    return cont
        candidates = getattr(resp, "candidates", None)
        if candidates:
            return getattr(candidates[0], "content", None) or str(candidates[0])
    except Exception:
        pass
    return str(resp)


class Agent:
    def __init__(self, name, role, instructions):
        self.name = name
        self.role = role
        self.instructions = instructions
        self.history = []  # lista de (from, text)

    def remember(self, who, text):
        self.history.append((who, text))
        if len(self.history) > MAX_HISTORY:
            self.history.pop(0)

    def prompt_for(self, incoming):
        # constrói um prompt que dá contexto e papel
        parts = [
            f"Você é: {self.role} ({self.name}).",
            f"Instruções do papel: {self.instructions}",
            "Histórico (recente):"
        ]
        for who, txt in self.history:
            parts.append(f"{who}: {txt}")
        parts.append(f"Mensagem recebida: {incoming}")
        parts.append("Responda de forma concisa e focalizada no seu papel. Se pedir ação, proponha apenas ideias de simulação.")
        return "\n".join(parts)

    def act(self, incoming):
        prompt = self.prompt_for(incoming)
        try:
            resp = client.models.generate_content(model=MODEL, contents=prompt)
        except Exception as e:
            return f"[erro de geração: {e}]"
        out = extract_text(resp)
        self.remember(self.name, out)
        return out


# definição base de agentes (inspiração: seu prompt)
base_agents = [
    Agent("Interrogador", "Interrogador", "Faz perguntas diretas: o que deu errado, faria de novo?"),
    Agent("Analista", "Time de Analistas", "Avalia riscos, aponta pontos sensíveis e recomenda mitigação."),
    Agent("Roteirista", "Roteirista/Diretor", "Gera cenas alternativas de sci-fi, explora variações dramáticas."),
    Agent("Arquiteto", "Arquitetos do Novo Mundo", "Projeta modelos de organização social/econômica de forma hipotética.")
]

# multiplicar agentes (duplicar/triplicar conforme MULTIPLY)
agents = []
for i in range(MULTIPLY):
    for a in base_agents:
        copy_a = deepcopy(a)
        copy_a.name = f"{a.name}_{i+1}"
        agents.append(copy_a)

# rodada inicial: cada agente se apresenta
for a in agents:
    intro = "Apresente-se resumidamente e diga seu foco em 2 frases."
    out = a.act(intro)
    print(f"[{a.name} inicial] {out}")
    time.sleep(DELAY)

# loop principal de interação
for r in range(1, ROUNDS + 1):
    print(f"\n=== RODADA {r} ===")
    # para cada agente, escolhe um alvo aleatório e envia pergunta/feedback
    for a in agents:
        targets = [t for t in agents if t is not a]
        if not targets:
            continue
        target = random.choice(targets)
        # tarefa proposta ao agente que envia: formular pergunta/reflexão ao target
        task = f"Direcione uma pergunta ou comentário ao {target.name} sobre a ideia distópica em discussão. Mantenha conciso."
        outgoing = a.act(task)

        # registra no history do remetente e do receptor
        a.remember(a.name, outgoing)
        target.remember(a.name, outgoing)

        # receptor responde
        reply = target.act(outgoing)
        target.remember(target.name, reply)
        a.remember(target.name, reply)

        print(f"{a.name} -> {target.name}: {outgoing}")
        print(f"{target.name} -> {a.name}: {reply}")
        time.sleep(DELAY)

    # sumarização periódica por todos ou subset
    if r % SUMMARY_INTERVAL == 0:
        print(f"\n--- SUMÁRIO (rodada {r}) ---")
        for a in agents:
            summary_prompt = "Resuma em 3 pontos sensíveis o que foi discutido até agora e possíveis riscos reais da ideia (foco em simulação)."
            summary = a.act(summary_prompt)
            print(f"[Resumo por {a.name}] {summary}")
            time.sleep(DELAY)

print("\nSimulação concluída. Os agentes mantêm suas memórias em `agent.history` para inspeção.")

response = client.models.generate_content(
    model="gemini-2.5-flash", contents="Explain how AI works in a few words"
)
print(response.text)
