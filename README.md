# dio-agent-appsec

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em **análise de vulnerabilidades**. Nenhum modelo foi treinado: o agente muda de comportamento só pelo que está escrito nos arquivos.

## A especialização e por quê

Um chat comum responde "a falha está na linha 12" e pronto. Um profissional de segurança primeiro pergunta o contexto, depois mede o risco e só então orienta a correção. Esta versão do DIO Agent faz isso: **pergunta antes de agir**, avalia **impacto, probabilidade e severidade** e orienta a correção de forma defensiva, em português e para quem está começando.

## O que foi criado ou alterado

| Arquivo | Tipo | O que faz |
|---------|------|-----------|
| `skills/vulnerability-analysis/SKILL.md` | novo | roteiro em 7 etapas que o agente segue |
| `skills/vulnerability-analysis/README.md` | novo | explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | novo | vulnerabilidade, ameaça, risco, tríade CID, referências e boas práticas |
| `agent/persona.md` | alterado | seção "Postura em segurança" |
| `AGENTS.md` | alterado | linha na tabela de skills e item na base de conhecimento |
| `lab/app_vulneravel.py`, `lab/app_corrigido.py` | novos | app de laboratório com SQL Injection e a versão corrigida |
| `lab/cenario-ubuntu.md` | novo | cenário de teste do servidor Ubuntu de laboratório |

## Como rodar o agente no harness

1. Instale o Hermes pela [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Clone este repositório: `git clone https://github.com/SEU-USUARIO/dio-agent-appsec.git`
3. **Abra o terminal dentro da pasta do projeto** e rode `hermes`. Aberto em outro lugar, ele não encontra os arquivos.
4. Peça: `Analise o lab/app_vulneravel.py como especialista em AppSec.`
5. Aplique a correção (`lab/app_corrigido.py`) e peça uma nova varredura.
6. Teste o cenário de `lab/cenario-ubuntu.md` e confira se ele pergunta o contexto primeiro.

## Melhoria escolhida

**Relatório sempre no mesmo formato.** Toda análise termina com resumo, falha (CWE/OWASP/ATT&CK), impacto, probabilidade, severidade, correção e validação. Assim é possível comparar casos diferentes lado a lado.

## Evidências

Veja a pasta [`prints/`](prints/LEIA-ME.md): análise do `app.py`, perguntas de contexto e comparação com um chat genérico.

## Segurança e ética

Todos os testes usam apenas código e servidores meus, de laboratório. O agente recusa alvos de terceiros e não entrega exploit pronto.

## Base

Projeto derivado do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da Digital Innovation One.
