# guard-ai-ambiental

Mentor de Cibersegurança e AppSec baseado no **DIO Agent**, focado em análise de vulnerabilidades, triagem defensiva e proteção de infraestrutura crítica ambiental e climática.

---

## 1. Especialização do Agente e Motivação

O **DIO Agent** foi especializado para atuar como um **Mentor de Cibersegurança e Segurança de Aplicações (AppSec)**, com foco na análise de vulnerabilidades em código-fonte, infraestrutura e **sistemas críticos de monitoramento ambiental e climático**.

A escolha dessa especialização parte de uma necessidade prática da área defensiva: estudantes e desenvolvedores frequentemente aprendem sintaxe ou comandos isolados sem avaliar o contexto de exposição, o impacto operacional e os pilares da segurança da informação afetados. Ao conectar AppSec com sistemas ambientais (como telemetria climática e estações de pesquisa remotas), o agente demonstra que falhas de integridade ou disponibilidade vão além de prejuízos financeiros, podendo comprometer dados científicos críticos e alertas ambientais.

---

## 2. Arquivos Criados e Alterados

* **Conhecimento (`guard-ai-ambiental/agent/knowledge/security-basics.md` — criado):** Reúne os conceitos fundamentais utilizados pelo agente (vulnerabilidade, ameaça, risco, Tríade CIA/CID, boas práticas defensivas e classificação de impacto elevado para sistemas ambientais e infraestrutura crítica).
* **Persona (`guard-ai-ambiental/agent/persona.md` — alterado):** Adicionada a postura de mentor em Cibersegurança/AppSec: investiga o ambiente antes de sugerir comandos, pensa como defensor e guia a correção segura sem entregar payloads ofensivos.
* **Nova Skill (`guard-ai-ambiental/skills/vulnerability-analysis/SKILL.md` e `README.md` — criados):** Define o fluxo obrigatório em 3 etapas: (1) levantamento de contexto antes de agir, (2) classificação padronizada de risco (Tríade CIA, MITRE ATT&CK / OWASP, Probabilidade, Impacto e Severidade) e (3) orientação de mitigação e validação.
* **Orquestração e Documentação (`guard-ai-ambiental/AGENTS.md` e `README.md` — alterados):** Registro da nova base de conhecimento e da skill `vulnerability-analysis` nas tabelas oficiais para ativação automática pelo harness.
* **Laboratório de Testes (`guard-ai-ambiental/app.py` e `test_app.py` — criados e validados):** Simulação de autenticação de um sistema de monitoramento ambiental contendo falha proposital de *SQL Injection*, posteriormente corrigida via consulta parametrizada e validada por testes automatizados e nova varredura.

---

## 3. Como Rodar no Harness (Hermes CLI) e Melhoria Escolhida

### Execução no Hermes CLI
1. Instale o Hermes CLI e abra o terminal diretamente na pasta do projeto onde está o `AGENTS.md`:
   ```bash
   cd guard-ai-ambiental
   hermes
