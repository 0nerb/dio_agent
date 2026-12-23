# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

> 🔐 **Esta versão tem uma especialização em cibersegurança.** Ela parte do [DIO Agent original](https://github.com/digitalinnovationone/dio-agent) e acrescenta uma skill de análise de vulnerabilidade. Veja [o que mudou e por quê](#-especialização-em-cibersegurança).

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🔐 Especialização em cibersegurança

### O que o agente passou a fazer

Diante de uma dúvida de segurança, o agente não responde direto. Ele entende o contexto, avalia impacto e probabilidade, define a severidade e orienta a correção.

### Por quê

A gravidade de uma falha depende de onde o sistema roda, de quais dados ele guarda e de quem consegue acessá-lo. Uma injeção de SQL é crítica em um site público com dados de clientes e apenas informativa em um laboratório local com dados fictícios. Uma resposta genérica ignora essa diferença. Esta especialização ensina o estudante a percebê-la.

### A melhoria escolhida

A melhoria é uma **matriz de severidade com um resumo padronizado**. O agente cruza impacto e probabilidade, sempre com os mesmos critérios, e fecha a análise com um registro que inclui a técnica do MITRE ATT&CK, a correção, como verificá-la e o que ficou como suposição. Assim, dá para conferir o raciocínio, e não só a conclusão.

| Impacto ↓ / Probabilidade → | Baixa | Média | Alta |
|-----------------------------|-------|-------|------|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Informativa | Baixa | Média |

A matriz é uma versão simplificada da [OWASP Risk Rating Methodology](https://owasp.org/www-community/OWASP_Risk_Rating_Methodology).

### Arquivos criados e alterados

| Arquivo | Situação | O que traz |
|---------|----------|------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | O processo que o agente segue |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | A explicação da skill para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Vulnerabilidade, ameaça, risco, a tríade e boas práticas |
| [`lab/app.py`](lab/app.py) | Criado | Login vulnerável de propósito, para testar a skill |
| [`agent/persona.md`](agent/persona.md) | Alterado | A postura do agente em temas de segurança |
| [`AGENTS.md`](AGENTS.md) | Alterado | O registro da skill e do novo conhecimento |
| `README.md` | Alterado | Esta seção e o registro da skill |

### Teste no laboratório

O [`lab/app.py`](lab/app.py) monta a consulta SQL juntando o que a pessoa digita. Ele usa só a biblioteca padrão do Python, guarda usuários fictícios em memória e aceita conexões apenas da própria máquina.

> ⚠️ O código é inseguro de propósito. Rode apenas localmente e nunca o publique em um servidor.

1. Na pasta do projeto, rode `python3 lab/app.py` e abra http://127.0.0.1:8000.
2. Entre com `admin` e `senha-ficticia-1`: o login funciona. Com outra senha, ele é recusado.
3. Digite `admin' --` no usuário e qualquer senha: o login é aceito sem a senha correta.
4. No harness, peça a análise ao agente:

```
Como especialista em AppSec, analise o arquivo lab/app.py: encontre a falha,
explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código.
```

O agente deve apontar a injeção de SQL (CWE-89), relacioná-la à técnica [T1190, Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) e reescrever a consulta com parâmetros.

Para ver as perguntas de contexto, abra uma conversa nova e não cite nenhum arquivo:

```
Meu login monta a consulta SQL juntando o texto que o usuário digita. É grave?
```

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/0nerb/dio_agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio_agent`; pelo .zip, `dio_agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidade](skills/vulnerability-analysis/README.md) | Avalia impacto, probabilidade e severidade de uma falha e orienta a correção | "Esse meu código de login é seguro?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio_agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO e segurança
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── lab/
│   └── app.py               Login vulnerável de propósito, só para estudo
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
