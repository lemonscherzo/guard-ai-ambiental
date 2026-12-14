# guard-ai-ambiental

Mentor de Cibersegurança e AppSec baseado no **DIO Agent**, focado em análise de vulnerabilidades, triagem defensiva e proteção de infraestrutura crítica ambiental e climática.

---

## 1. Especialização do Agente e Motivação

O **DIO Agent** foi especializado para atuar como um **Mentor de Cibersegurança e Segurança de Aplicações (AppSec)**, com foco na análise de vulnerabilidades em código-fonte, infraestrutura e **sistemas críticos de monitoramento ambiental e climático**.

A escolha dessa especialização nasce da urgência inadiável de tratar a cibersegurança como pilar vital — e não opcional — na proteção de infraestruturas ambientais e climáticas. No cenário atual de crise climática, sistemas de telemetria, redes de sensores remotos e estações de pesquisa deixaram de ser meras ferramentas acadêmicas para se tornarem ativos críticos de defesa civil e soberania científica. Uma única brecha de integridade ou disponibilidade nesses ambientes não gera apenas prejuízo financeiro: pode adulterar séries históricas irrecuperáveis, silenciar alertas precoces de desastres naturais e comprometer decisões estratégicas de preservação. Por isso, o agente combate o aprendizado superficial de comandos isolados e impõe uma postura defensiva rigorosa, exigindo que cada linha de código e cada servidor exposto sejam avaliados sob o peso real do impacto ambiental e operacional.

---

## 2. Arquivos Criados e Alterados

* **Knowledge (`guard-ai-ambiental/agent/knowledge/security-basics.md` — criado):** Reúne os conceitos fundamentais utilizados pelo agente (vulnerabilidade, ameaça, risco, Tríade CIA/CID, boas práticas defensivas e classificação de impacto elevado para sistemas ambientais e infraestrutura crítica).
* **Persona (`guard-ai-ambiental/agent/persona.md` — alterado):** Adicionada a postura de mentor em Cibersegurança/AppSec: investiga o ambiente antes de sugerir comandos, pensa como defensor e guia a correção segura sem entregar payloads ofensivos.
* **Nova Skill (`guard-ai-ambiental/skills/vulnerability-analysis/SKILL.md` e `README.md` — criados):** Define o fluxo obrigatório em 3 etapas: (1) levantamento de contexto antes de agir, (2) classificação padronizada de risco (Tríade CIA, MITRE ATT&CK / OWASP, Probabilidade, Impacto e Severidade) e (3) orientação de mitigação e validação.
* **Documentação (`guard-ai-ambiental/AGENTS.md` e `README.md` — alterados):** Registro da nova base de conhecimento e da skill `vulnerability-analysis` nas tabelas oficiais para ativação automática pelo harness.
* **Laboratório de Testes (`guard-ai-ambiental/app.py` e `test_app.py` — criados e validados):** Simulação de autenticação de um sistema de monitoramento ambiental contendo falha proposital de *SQL Injection*, posteriormente corrigida via consulta parametrizada e validada por testes automatizados e nova varredura.

---

## 3. Como Rodar no Harness (Hermes CLI) e Melhoria Escolhida

### Execução no Hermes CLI
1. Instale o Hermes CLI e abra o terminal diretamente na pasta do projeto onde está o `AGENTS.md`:
   ```bash
   cd guard-ai-ambiental
   hermes
2. O harness carrega automaticamente o AGENTS.md, a persona e as skills registradas. Basta interagir em linguagem natural enviando um código para revisão ou descrevendo um cenário de servidor.

### Melhoria Escolhida: Validação em Cenários Reais e Críticos da Área Ambiental e Climática

Como evolução principal além da revisão estática de código (app.py), o agente foi instruído para realizar triagem investigativa obrigatória e avaliação de impacto ambiental/crítico antes de recomendar qualquer comando em infraestruturas remotas.

Para validar essa melhoria na prática, foi conduzida uma simulação de incidente em um servidor Linux de uma estação de pesquisa científica na Antártida, operando com interface SSH exposta na rede externa e envio de telemetria climática via satélite:

    Análise inicial do app.py: Identificação de SQL Injection (MITRE ATT&CK T1190), avaliação pela Tríade CIA e orientação de correção.

    Triagem investigativa no cenário crítico da Antártida: O agente recusou-se a sugerir comandos cegos, solicitando primeiro o contexto do enlace satelital, nível de exposição pública e distribuição Linux para evitar interrupção na coleta climática ou perda de acesso remoto.

    Mitigação e revalidação do app.py: Aplicação de consulta parametrizada e confirmação via testes unitários e nova varredura de que a vulnerabilidade foi eliminada.

## 4. Teste do Agente (Hermes CLI)

### Etapa 1 — Análise Inicial de Vulnerabilidade em `app.py` (SQL Injection & MITRE ATT&CK)
![Análise inicial do app.py](guard-ai-ambiental/resultados/analise-app-py.png)

### Etapa 2 — Cenário Crítico na Antártida: Triagem Investigativa e Contenção Segura
![Cenário Antártida - Parte 1](guard-ai-ambiental/resultados/cenario1.png)

![Cenário Antártida - Parte 2](guard-ai-ambiental/resultados/cenario2.png)

![Cenário Antártida - Parte 3](guard-ai-ambiental/resultados/cenario3.png)

![Cenário Antártida - Parte 4](guard-ai-ambiental/resultados/cenario4.png)

![Cenário Antártida - Parte 5](guard-ai-ambiental/resultados/cenario5.png)

### Etapa 3 — Mitigação Parametrizada, Testes Unitários e Revalidação de `app.py`
![Resultado final e validação](guard-ai-ambiental/resultados/resultado-final.png)

---

## Créditos e Metodologia de Estudo

Este projeto foi desenvolvido, configurado e validado em ambiente local com apoio do **Google Gemini** para revisão de conceitos de AppSec e Tríade CIA, estruturação da skill `vulnerability-analysis` (`SKILL.md`), ajustes do cenário crítico de monitoramento ambiental na Antártida no **Hermes CLI** e organização da documentação.
