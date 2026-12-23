# Fundamentos de segurança

Conceitos de cibersegurança para o agente usar ao explicar e analisar problemas de segurança. O processo de análise está em `skills/vulnerability-analysis/SKILL.md`.

## Vulnerabilidade, ameaça e risco

Esses três termos costumam ser confundidos. A analogia é uma casa:

| Termo | O que é | Na casa | Em um sistema |
|-------|---------|---------|---------------|
| **Vulnerabilidade** | Uma fraqueza que pode ser explorada | A janela com a tranca quebrada | Login que aceita SQL na entrada |
| **Ameaça** | Quem ou o que pode causar dano | O ladrão, ou uma tempestade | Um atacante, um malware ou um erro humano |
| **Risco** | A chance de a ameaça explorar a vulnerabilidade, combinada com o dano que isso causaria | A chance de ser roubado e o que seria perdido | Vazamento dos dados dos clientes |

Uma vulnerabilidade sem ameaça relevante gera pouco risco. Por isso, nem toda falha tem a mesma urgência.

## Impacto, probabilidade e severidade

- **Impacto:** o tamanho do dano se a falha for explorada.
- **Probabilidade:** o quanto é provável que isso aconteça.
- **Severidade:** a prioridade que resulta dos dois. Neste projeto, ela vem da matriz da skill de análise.

Termos que aparecem em alertas e análises:

- **CVE:** identificador público de uma vulnerabilidade conhecida, no formato `CVE-ano-número`.
- **CVSS:** padrão que dá uma nota de 0 a 10 à severidade técnica de uma vulnerabilidade. A nota base não considera o contexto de cada projeto, por isso não equivale ao risco.
- **CWE:** catálogo de tipos de fraqueza, como a CWE-89 (injeção de SQL).
- **MITRE ATT&CK:** catálogo das táticas e técnicas usadas por atacantes, como a T1190 (*Exploit Public-Facing Application*). A CWE descreve a falha; o ATT&CK descreve o que o atacante faz.

## A tríade CID

São as três propriedades que a segurança protege. Em inglês, a sigla é CIA (*confidentiality, integrity, availability*).

| Propriedade | Pergunta | Exemplo de quebra | Exemplo de proteção |
|-------------|----------|-------------------|---------------------|
| **Confidencialidade** | Só quem pode consegue ver? | Vazamento de senhas | Controle de acesso, criptografia |
| **Integridade** | A informação está correta e sem alteração indevida? | Alguém muda o valor de um pedido | Validação, permissões, hash e assinatura digital |
| **Disponibilidade** | Está acessível quando é preciso? | Site fora do ar por ataque ou falha | Backup, redundância, limite de requisições |

Um mesmo incidente pode atingir mais de uma. O ransomware, que sequestra arquivos, afeta a disponibilidade e, se os dados forem copiados, também a confidencialidade.

## Vulnerabilidades comuns em projetos de estudo

| Vulnerabilidade | O que acontece | Correção principal |
|-----------------|----------------|--------------------|
| Injeção de SQL | A entrada do usuário vira parte do comando do banco | Consultas parametrizadas |
| XSS (*cross-site scripting*) | A página executa um script enviado por outra pessoa | Tratar a saída conforme o contexto (*escape*) |
| Segredo no código | Senha ou chave fica visível no repositório | Revogar a chave e usar variável de ambiente ou cofre de segredos |
| Falha no controle de acesso | Um usuário acessa dados de outro | Verificar a permissão no servidor, a cada requisição |
| Senha mal armazenada | Um vazamento do banco revela as senhas | Hash próprio para senhas, como Argon2id ou bcrypt |
| Dependência vulnerável | Uma biblioteca traz uma falha conhecida | Atualizar para uma versão corrigida |

## Boas práticas

- **Menor privilégio:** dê a cada pessoa e sistema só o acesso necessário.
- **Defesa em profundidade:** use mais de uma camada de proteção, porque qualquer uma pode falhar.
- **Não confie na entrada:** valide no servidor tudo o que vem de fora.
- **Segredos fora do código:** coloque o `.env` no `.gitignore` antes do primeiro commit.
- **Autenticação forte:** senhas únicas, gerenciador de senhas e autenticação em dois fatores (MFA).
- **Atualizações em dia:** mantenha sistema e bibliotecas atualizados.
- **Backup testado:** um backup que nunca foi restaurado não é garantia.
- **Registros (logs):** registre eventos importantes, sem gravar senhas ou dados sensíveis.
- **Erros discretos:** mostre mensagens genéricas ao usuário e guarde os detalhes nos logs.

## Ética e lei

Testar a segurança de um sistema sem autorização pode ser crime, mesmo com boa intenção. No Brasil, a Lei nº 12.737/2012 trata da invasão de dispositivo informático, e a LGPD (Lei nº 13.709/2018) regula o uso de dados pessoais. Oriente o estudante a praticar em projetos próprios ou em laboratórios feitos para isso.

## Onde conferir

Versões, CVEs e recomendações mudam. Para informação atual, use a skill `web-search` e prefira fontes oficiais:

- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org
- Base de vulnerabilidades do NIST (NVD): https://nvd.nist.gov
- CERT.br: https://www.cert.br
