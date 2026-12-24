# Reuniva AI Factory

Harness de inteligência compartilhada do Reuniva, uma plataforma SaaS de gestão eclesiástica. Este repositório reúne o contexto de produto e engenharia, as skills, os agentes e os fluxos de trabalho usados para desenvolver e revisar funcionalidades com o Codex e o Oh My Codex (OMX).

O [índice de produto e engenharia](docs/indice-reuniva.md) reúne as referências canônicas. O [AGENTS.md](AGENTS.md) define as regras operacionais dos agentes.

## Primeiros passos

### Requisitos

- Git e acesso aos repositórios do Reuniva.
- Codex e OMX instalados para executar os fluxos com agentes.
- Python 3 para verificar e sincronizar a documentação compartilhada.
- GitHub CLI (`gh`) e acesso ao GitHub para trabalhar com Issues e pull requests.

### Preparar o workspace

```bash
git clone git@github.com:MiqueiasGFernandes/reuniva-ai-factory.git
cd reuniva-ai-factory
mkdir -p worktrees
git clone https://github.com/MiqueiasGFernandes/reuniva-api worktrees/reuniva-api
```

Caso já tenha um checkout da API, reutilize-o no caminho definido em [repositories.yml](repositories.yml). Os dois repositórios têm históricos Git independentes.

Verifique as ferramentas e a sincronização das referências.

```bash
codex --version
omx --version
python3 scripts/sync_shared_knowledge.py
```

### Executar o Autopilot para uma Issue da API

Na primeira configuração do OMX neste checkout, execute `omx setup --scope project --no-merge-agents` na raiz do factory para instalar os hooks e os agentes locais. Abra a sessão com `./scripts/omx-reuniva` e envie, por exemplo, `$autopilot Execute a Issue #6 da reuniva-api`. O script também pode ser chamado pelo caminho absoluto a partir de um checkout da API.

Mantenha a sessão líder, os comandos `omx` e os artefatos de orquestração na raiz do factory. O [feature-harness](.codex/skills/feature-harness/SKILL.md) direciona o Git, o Spec Kit, os testes e as alterações de código ao checkout da Issue. O Autopilot usa os hooks, as funções nativas e as ferramentas de objetivos do Codex na sessão lançada pelo OMX.

Se `omx doctor` indicar um ponteiro de sessão obsoleto, rode `omx session pointer recover --json` na raiz do factory antes de iniciar uma nova sessão. O comando verifica o dono do ponteiro e preserva os artefatos da sessão anterior.

## Como usar as skills

Invoque uma skill com `$nome-da-skill` na conversa com o Codex, seguida do contexto da tarefa. Os exemplos abaixo são prompts para o agente.

| Objetivo | Exemplo de prompt |
| --- | --- |
| Investigar um comportamento | `$analyze Investigue a revogação de acesso ao rol de membros.` |
| Planejar uma mudança | `$plan Planeje a próxima etapa da melhoria do rol de membros.` |
| Esclarecer requisitos ambíguos | `$deep-interview Esclareça os requisitos desta funcionalidade.` |
| Escolher uma abordagem de produto | `$pm-skills-navigator Ajude a validar a hipótese de redução de retrabalho na secretaria.` |
| Entregar uma Issue da API | `$feature-harness Execute a Issue indicada até a entrega autorizada.` |
| Revisar mudanças da API | `$changes-review Revise as alterações da branch atual.` |

### Descoberta de produto

Consulte a [Constituição](.specify/memory/constitution.md), o [PRD do piloto da secretaria](docs/prd-piloto-secretaria.md) e as evidências existentes. Use o [PM Skills Navigator](.codex/skills/pm-skills-navigator/SKILL.md) para selecionar a próxima skill conforme a etapa de validação.

### Entrega de uma funcionalidade

O [feature-harness](.codex/skills/feature-harness/SKILL.md) coordena a execução de uma Issue da API, desde os critérios de aceite até a validação, revisão e publicação autorizada. Ele utiliza o Spec Kit no checkout da API e o OMX para coordenar os agentes.

O fluxo contempla especificação, esclarecimento, planejamento, tarefas, análise, implementação e convergência. Mantenha a relação entre Issue, spec, branch, testes e PR. Consulte o guia de desenvolvimento da API em `worktrees/reuniva-api/docs/desenvolvimento.md` para os comandos e verificações aplicáveis.

### Seleção de contexto

- Carregue apenas a skill necessária à tarefa atual e os arquivos de apoio que ela realmente exigir.
- Use as regras compartilhadas do `AGENTS.md` e consulte os documentos canônicos conforme o escopo.
- Utilize `$team`, `$ralplan` ou `$ultragoal` quando o fluxo exigir as respectivas etapas e condições de execução.
- Revise a procedência de novas skills, scripts e extensões antes de utilizá-los. Configure notificações externas e publicação somente com a autorização correspondente.

## Sincronizar conhecimento compartilhado

A Constituição, o PRD, a pesquisa inicial e os padrões de engenharia são mantidos neste harness. A API possui cópias para uso independente.

Verifique se as cópias correspondem às fontes canônicas.

```bash
python3 scripts/sync_shared_knowledge.py
```

Após revisar e reconciliar as diferenças, sincronize e verifique novamente.

```bash
python3 scripts/sync_shared_knowledge.py --apply
python3 scripts/sync_shared_knowledge.py
```

O parâmetro `--apply` sobrescreve os quatro documentos compartilhados no checkout `worktrees/reuniva-api`. Revise as alterações em ambos os repositórios antes de integrá-las.

## Estrutura do repositório

| Caminho | Responsabilidade |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Regras do workspace e orquestração OMX. |
| [`repositories.yml`](repositories.yml) | Repositórios de trabalho e seus caminhos. |
| [`docs/`](docs/) | Referências de produto, domínio e engenharia. |
| [`.specify/memory/constitution.md`](.specify/memory/constitution.md) | Princípios e restrições canônicas do Reuniva. |
| [`.codex/skills/`](.codex/skills/) | Biblioteca de workflows e métodos especializados. |
| [`.codex/agents/`](.codex/agents/) e [`.codex/prompts/`](.codex/prompts/) | Funções nativas dos agentes e orientações especializadas. |
| [`scripts/`](scripts/) | Automação da sincronização de referências. |
| `worktrees/` | Checkouts locais dos repositórios de trabalho. |

## Referências

- [Índice de produto e engenharia](docs/indice-reuniva.md)
- [PRD do piloto da secretaria](docs/prd-piloto-secretaria.md)
- [Pesquisa das primeiras funcionalidades](docs/pesquisa-primeiras-funcionalidades.md)
- [Mapa do domínio](docs/dominio-reuniva.md)
- [Padrões de engenharia](docs/padroes-engenharia.md)
- [Guia de revisão técnica](docs/revisao-reuniva.md)
