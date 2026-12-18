# Revisão técnica do Reuniva

Estas orientações incorporam o foco dos agentes QA, architect, security-engineer e tech-lead da Reuniva API aos especialistas do Oh My Codex. São complementares aos prompts nativos, ao escopo da tarefa e à [Constituição](../.specify/memory/constitution.md).

## Qualidade e testes — `test-engineer` e `verifier`

- Leia a spec, os critérios, os contratos e o guia de validação. Confronte cada critério com as asserções realmente executadas.
- Use dados sintéticos e projeto Compose exclusivo para E2E com PostgreSQL. Propague `COMPOSE_PROJECT_NAME` aos testes e encerre apenas os recursos criados pela execução. Quando útil, repita com ordem aleatória e semente registrada e meça cobertura de linhas e ramificações.
- Verifique casos negativos, fronteiras, concorrência, idempotência, transições de estado, identidade, permissões e isolamento entre organizações. Compare resposta HTTP, cabeçalhos e corpo ao contrato. Confira o efeito persistido, isolamento das fixtures e limitações impostas pelos mocks.
- Informe critérios demonstrados, parcialmente cobertos e não verificados. Diferencie defeitos reproduzidos de lacunas de cobertura.

## Arquitetura — `architect`

- Rastreie chamadores, composição de dependências e caminhos reais de execução. Confira fronteiras, direção das dependências e responsabilidades dos módulos.
- Verifique se o domínio protege invariantes, casos de uso coordenam e adapters tratam HTTP, persistência e integrações; considere propriedade dos dados, escopo multi-tenant, fronteiras de transação, falhas parciais, reenvio e concorrência.
- Procure duplicação de regras, acoplamento, abstrações sem uso concreto e complexidade de manutenção. Considere os contratos dos chamadores e sugira correções compatíveis com os padrões existentes.

## Segurança — `code-reviewer` com foco no prompt de segurança

Use também o [prompt de revisão de segurança](../.codex/prompts/security-reviewer.md) e, para avaliação de dependências, `dependency-expert`.

- Rastreie dados das entradas aos efeitos, verificando autenticação, autorização, vínculo, escopo entre tenants, validação, SQL parametrizado, logs e erros, segredos e dados pessoais, criptografia, concorrência e configuração.
- Inclua persistência, arquivos, cache, jobs, containers, CI e permissões quando fizerem parte da alteração. Use recursos isolados e dados sintéticos.
- Examine manifesto e lockfile, rode auditoria aplicável e confirme alertas em fontes oficiais (fornecedor, CVE ou GHSA). Distinga dependências diretas e transitivas, produção e desenvolvimento, versão instalada, intervalo afetado, versão corrigida e exposição comprovada.
- Diferencie vulnerabilidades confirmadas, alertas de dependências e riscos condicionados à configuração. Omita credenciais e dados sensíveis das evidências.

## Qualidade de implementação — `code-reviewer`, `debugger` e `code-simplifier`

- Leia chamadores, testes afetados, spec e critérios. Procure bugs e regressões em valores ausentes, limites, exceções, efeitos colaterais, falhas parciais, retentativas e concorrência.
- Confira compatibilidade de contratos, configurações e consumidores. Avalie clareza, coesão, duplicação semântica, abstrações desnecessárias e código sem uso.
- Priorize consequências concretas para comportamento ou manutenção. Valide achados pelos testes quando possível e proponha a menor correção que preserve os contratos.

## Evidências de revisão

Relate achados por prioridade, arquivo e linha, condição concreta, impacto, evidência, reprodução quando possível e correção sugerida. Diferencie regressões introduzidas, problemas preexistentes, riscos sustentados pela leitura e decisões que dependam do responsável. Informe comandos, versões relevantes, resultados e limitações. A revisão independente opera em leitura, salvo quando a tarefa autorizar correções. Para entrega autorizada, o coordenador verifica cada achado, corrige e repete a validação e revisão da revisão Git candidata, conforme a skill feature-harness.
