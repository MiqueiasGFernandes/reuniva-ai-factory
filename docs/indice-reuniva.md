# Inteligência compartilhada do Reuniva

O `reuniva-ai-factory` concentra o contexto de produto e engenharia que orienta os agentes do Reuniva. O Oh My Codex (OMX) coordena o trabalho conforme o [AGENTS.md](../AGENTS.md).

## Produto e domínio

| Fonte de referência | Conteúdo |
| --- | --- |
| [Constituição do Reuniva](../.specify/memory/constitution.md) | Visão, públicos, capacidades, princípios de produto, arquitetura, segurança, qualidade e governança. A versão 2.1.1 está proposta, com ratificação pendente. |
| [PRD do piloto da secretaria](prd-piloto-secretaria.md) | Problema, hipótese de público, jornada do rol de membros, indicadores, requisitos, limites e critérios de aprendizado. |
| [Pesquisa das primeiras funcionalidades](pesquisa-primeiras-funcionalidades.md) | Evidências, comparação das alternativas e justificativa para priorizar a secretaria. |
| [Padrões de engenharia](padroes-engenharia.md) | Convenções técnicas já estabelecidas no Reuniva API, incluindo domínio, ports, adapters, erros, persistência e logs. |
| [Mapa de domínio](dominio-reuniva.md) | Síntese das jornadas e conceitos das specs e ADRs da API, com referências rastreáveis. |

O Reuniva é um SaaS multi-tenant de gestão eclesiástica. A iniciativa de produto atualmente priorizada nos documentos é validar a redução de retrabalho na secretaria, especialmente na manutenção e na entrega do rol de membros. Os resultados e a disposição para pagar ainda são hipóteses a validar. As demais capacidades da Constituição representam a visão de produto e não comprovam disponibilização em produção.

## Repositórios e responsabilidade

| Repositório | Responsabilidade |
| --- | --- |
| `reuniva-ai-factory` | Contexto compartilhado, princípios de produto e tecnologia, biblioteca de skills, orquestração e revisão. |
| [reuniva-api](../worktrees/reuniva-api/) | Código, especificações e ADRs vinculados às funcionalidades da API, modelos, contratos, migrations, ambientes, CI e procedimentos de execução. |

Clone os repositórios de trabalho em `./worktrees/`, conforme a configuração em [repositories.yml](../repositories.yml). O caminho padrão para a API é `./worktrees/reuniva-api`, relativo à raiz deste repositório. Quando houver worktree de uma Issue, execute os comandos de desenvolvimento naquela worktree e confira a branch, o estado Git e as instruções locais. Os repositórios têm históricos Git independentes.

A Constituição, o PRD, a pesquisa e os padrões de engenharia têm fonte canônica neste harness. O mapa de domínio é uma síntese para consulta e acompanha as specs e ADRs da API. A API mantém cópias compatíveis com o Spec Kit e com o uso independente do repositório. Ao evoluir essas referências, altere a fonte no harness, confira a diferença e sincronize as cópias com o procedimento abaixo. Desvios devem ser reconciliados antes de substituir uma cópia que contenha decisões novas.

### Sincronizar conhecimento compartilhado

Na raiz do harness, execute:

```sh
python3 scripts/sync_shared_knowledge.py
```

O comando apenas verifica as cópias e retorna erro se detectar divergência. Compare as versões e incorpore eventuais decisões legítimas do checkout da API à fonte canônica. Depois de reconciliar as diferenças, execute:

```sh
python3 scripts/sync_shared_knowledge.py --apply
python3 scripts/sync_shared_knowledge.py
```

A opção `--apply` sobrescreve os quatro documentos espelhados no checkout da API em `worktrees/reuniva-api`. Revise as alterações nos dois repositórios antes de integrá-las em seus respectivos históricos Git.

## Entender o trabalho da API

Consulte estes arquivos no checkout efetivamente selecionado para a tarefa:

- [Índice local dos agentes da API](../worktrees/reuniva-api/AGENTS.md) e [orientações para agentes](../worktrees/reuniva-api/docs/orientacoes-agentes.md).
- [Desenvolvimento e validação](../worktrees/reuniva-api/docs/desenvolvimento.md), com os comandos, o fluxo de Issues e as prioridades.
- [Guia do harness E2E](../worktrees/reuniva-api/docs/guia-harness.md), com jornadas, evidências e pendências de validação.
- [Especificações da API](../worktrees/reuniva-api/specs/), com requisitos, planos, tarefas, contratos e ADRs. Os diretórios 001 a 009 descrevem organização, primeiro administrador, autenticação, logout, acesso ao rol, vínculos, revogação, criação de conta e recuperação. O diretório 010 descreve o ciclo de desenvolvimento e operação.
- `package.json`, `.nvmrc`, `docker-compose.yml`, `.github/workflows/merge-gate.yml` e código e testes pertinentes para confirmar a implementação e os comandos vigentes.

Para questões de estado atual, confira a Issue, seus critérios, comentários e dependências, a revisão Git e o comportamento implementado. As Issues do GitHub são a fonte da verdade do backlog. A documentação histórica e o README podem estar desatualizados em relação à implementação. Qualquer decisão ainda não aprovada deve ser tratada como proposta.

## Fluxo integrado de produto e engenharia

- Para descoberta, posicionamento, pesquisa, jornada, priorização ou métricas, use [PM Skills Navigator](../.codex/skills/pm-skills-navigator/SKILL.md) para escolher a skill adequada à evidência disponível. Consulte a Constituição e o PRD antes de propor mudanças.
- Para implementação local clara, siga o fluxo comum do OMX. Para ambiguidades materiais, use `$deep-interview`; para planejamento, `$plan` ou `$ralplan` conforme a complexidade e os pré-requisitos; para execução coordenada, `$team` ou `$ultragoal` quando o fluxo aplicável exigir. `$autopilot` mantém sua sequência supervisionada.
- Para o ciclo completo de uma Issue da API até o deploy verificado, use [feature-harness](../.codex/skills/feature-harness/SKILL.md). O Spec Kit organiza os artefatos de especificação da API e o OMX coordena o trabalho e os especialistas. Os scripts e templates do Spec Kit devem ser executados na API.
- Mantenha uma Issue por spec e branch, preserve os critérios originais e o vínculo entre Issue, plano, implementação e testes. Dependências definem a ordem de execução. Acompanhe a Issue e o PR até a condição de conclusão autorizada pelo usuário.
- Examine criticamente propostas, inclusive do responsável pelo projeto. Apresente alternativas, evidências e recomendação quando houver uma decisão material de produto, segurança, arquitetura, dados ou custo. Preserve decisões já aprovadas e prossiga autonomamente em escolhas reversíveis.
- Antes de concluir trabalho de engenharia, verifique os critérios de aceite, a Definition of Done da Constituição, os testes aplicáveis e as evidências de validação. Publicações, envios externos e operações que afetem produção exigem a autoridade correspondente.

## Especialidades de revisão

As responsabilidades dos quatro agentes da API estão incorporadas como orientações de domínio para os especialistas do OMX. Use [revisão técnica do Reuniva](revisao-reuniva.md) ao delegar ou executar uma revisão. A skill [changes-review](../.codex/skills/changes-review/SKILL.md) coordena as quatro especialidades com as funções nativas do OMX. As funções, modelos e prompts nativos do OMX continuam definidos nas superfícies instaladas.

## Configuração e atualização

O OMX e o Spec Kit conservam suas configurações e seus ambientes próprios. O CodeGraph da API é relativo ao checkout da API; seus índices e binários locais, hooks RTK, configurações de deploy, credenciais, dependências e estados de execução não são conhecimento compartilhado. Consulte essas capacidades no ambiente que as possui.

As skills incorporadas neste harness são uma biblioteca de consulta seletiva. A biblioteca de produto foi importada com os recursos anexos disponíveis; a configuração e os scripts de manutenção da biblioteca original não estavam presentes no checkout da API. Use o mapa do navegador e as instruções de cada skill instalada. A API conserva suas skills locais para execução independente, incluindo catálogos genéricos e integrações específicas de terceiros. Quando a tarefa envolver uma integração ausente no harness, procure a skill pertinente no catálogo local da API ou use a capacidade instalada e apropriada. Evite carregar catálogos inteiros no contexto dos agentes.
