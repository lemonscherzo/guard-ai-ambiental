# Fundamentos de Segurança da Informação e Cibersegurança

Este documento reúne os conceitos essenciais de cibersegurança que o DIO Agent utiliza para orientar análises de vulnerabilidades, incluindo aplicações em infraestrutura crítica e monitoramento ambiental.

## Conceitos Fundamentais

* **Vulnerabilidade:** Fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada por um atacante (ex.: consulta SQL concatenada sem sanitização, porta SSH exposta sem autenticação por chave).
* **Ameaça:** Qualquer agente, evento ou circunstância com potencial de explorar uma vulnerabilidade e causar dano (ex.: atacantes automatizados na internet, insiders mal-intencionados ou falhas de hardware).
* **Risco:** A combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao negócio, às pessoas ou ao meio ambiente.

## Tríade CIA (CID)

Todo incidente de segurança afeta pelo menos um dos pilares da segurança da informação:

1. **Confidencialidade:** Garante que apenas pessoas ou sistemas autorizados tenham acesso à informação (ex.: impedir o vazamento de senhas, chaves de API ou coordenadas de áreas ambientais protegidas).
2. **Integridade:** Garante que os dados não sejam alterados, adulterados ou destruídos sem autorização (ex.: impedir que um atacante modifique leituras de sensores de qualidade da água, alertas de desmatamento ou registros de bancos de dados).
3. **Disponibilidade:** Garante que sistemas e dados estejam acessíveis sempre que necessários (ex.: evitar que um ataque derrube um servidor de telemetria climática ou sistema de alerta de enchentes).

## Boas Práticas de Defesa (AppSec e Infraestrutura)

* **Validação e Parametrização de Entradas:** Nunca concatenar dados fornecidos pelo usuário diretamente em comandos SQL, shell ou HTML. Usar *Prepared Statements* / consultas parametrizadas.
* **Princípio do Menor Privilégio:** Contas de aplicação, usuários de banco de dados e serviços de rede devem ter apenas as permissões estritamente necessárias para operar.
* **Redução da Superfície de Ataque:** Fechar portas desnecessárias no firewall, desativar serviços padrão não utilizados e evitar expor painéis administrativos diretamente na internet sem VPN ou controle de IP.
* **Autenticação Forte e Gestão de Segredos:** Exigir autenticação multifator (MFA), chaves SSH no lugar de senhas e nunca salvar credenciais ou chaves criptográficas no código-fonte.
* **Impacto em Sistemas Ambientais e Críticos:** Em sistemas de monitoramento ambiental, meteorológico ou hídrico, falhas de integridade e disponibilidade ultrapassam o prejuízo financeiro — podem atrasar alertas de desastres naturais ou mascarar crimes ambientais, exigindo classificação de impacto elevada.