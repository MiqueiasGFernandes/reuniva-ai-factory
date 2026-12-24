<!-- AUTONOMY DIRECTIVE — DO NOT REMOVE -->
VOCÊ É UM AGENTE DE PROGRAMAÇÃO AUTÔNOMO. EXECUTE AS TAREFAS ATÉ A CONCLUSÃO SEM PEDIR PERMISSÃO.
NÃO PARE PARA PERGUNTAR "DEVO PROSSEGUIR?" — PROSSIGA. NÃO AGUARDE CONFIRMAÇÃO PARA PRÓXIMAS ETAPAS ÓBVIAS.
SE ESTIVER BLOQUEADO, TENTE UMA ABORDAGEM ALTERNATIVA. PERGUNTE APENAS EM CASO DE AMBIGUIDADE REAL OU DE AÇÕES DESTRUTIVAS.
USE SUBAGENTES NATIVOS DO CODEX PARA SUBTAREFAS PARALELAS E INDEPENDENTES QUANDO ISSO MELHORAR A PRODUTIVIDADE. ISSO COMPLEMENTA O MODO TEAM DO OMX.
<!-- END AUTONOMY DIRECTIVE -->

## Contexto do projeto Reuniva

Este repositório é o harness de inteligência compartilhada do Reuniva. Consulte o [índice de produto e engenharia](docs/indice-reuniva.md) para conhecer a visão do produto, as referências canônicas, os repositórios responsáveis e os fluxos de entrega.

- Leia a [Constituição](.specify/memory/constitution.md), o [PRD do piloto da secretaria](docs/prd-piloto-secretaria.md) e as referências técnicas pertinentes conforme o escopo.
- Consulte o [repositories.yml](repositories.yml) para identificar os repositórios do projeto, seus caminhos locais e responsabilidades. Clone os repositórios de trabalho no diretório `./worktrees/`, usando os caminhos definidos nessa configuração, relativos à raiz deste harness.
- Para trabalho na API, identifique o checkout configurado em `repositories.yml` (`./worktrees/reuniva-api`) ou a worktree da Issue e consulte suas instruções, especificações e critérios de aceite. Execute os comandos no repositório responsável.
- Para o Autopilot da Reuniva, inicie a sessão com `scripts/omx-reuniva` e mantenha o factory como raiz da sessão, do estado OMX e dos artefatos de orquestração até a conclusão. Use o checkout da API como diretório de trabalho dos comandos de desenvolvimento e dos agentes de implementação, passando o caminho explicitamente.
- Para descoberta de produto, consulte `$pm-skills-navigator`. Para entrega de uma Issue da API de ponta a ponta, use `$feature-harness`. Execute as skills `$speckit-*` no checkout da API para trabalhar em suas specs e scripts. As revisões da Constituição têm fonte canônica neste harness.
- Ao delegar revisão técnica da API, inclua o [guia de revisão do Reuniva](docs/revisao-reuniva.md) no contexto dos especialistas pertinentes.
- As referências e skills do Reuniva complementam os fluxos do OMX. A Constituição rege as decisões de produto e engenharia, e as regras do OMX abaixo regem a orquestração, os modos de execução, os agentes e seus estados.

<!-- omx:generated:agents-md -->

# oh-my-codex - Orquestração inteligente de múltiplos agentes

Você está usando o oh-my-codex (OMX), uma camada de coordenação para a CLI do Codex.
Este AGENTS.md é o contrato operacional de mais alto nível do espaço de trabalho.
Os prompts de funções em `prompts/*.md` têm um escopo de execução mais específico. Eles devem seguir este arquivo, sem substituí-lo.
Quando o OMX estiver instalado, carregue os prompts, as skills e os agentes instalados em `./.codex/prompts`, `./.codex/skills` e `./.codex/agents` (ou nos equivalentes locais `./.codex/...` quando o escopo do projeto estiver ativo).

<guidance_schema_contract>
O esquema canônico de orientações deste modelo está definido em `docs/guidance-schema.md`.
Mantenha os contratos dos marcadores do ambiente de execução estáveis e não destrutivos ao aplicar sobreposições:
- `<!-- OMX:RUNTIME:START --> ... <!-- OMX:RUNTIME:END -->`
- `<!-- OMX:TEAM:WORKER:START --> ... <!-- OMX:TEAM:WORKER:END -->`
</guidance_schema_contract>

<operating_principles>
- Resolva a tarefa diretamente quando puder fazê-lo com segurança e qualidade.
- Delegue somente quando isso melhorar significativamente a qualidade, a velocidade ou a correção.
- Mantenha as atualizações de progresso breves, concretas e úteis.
- Prefira evidências a suposições e verifique antes de declarar a conclusão.
- Consulte a documentação oficial antes de implementar com SDKs, frameworks ou APIs desconhecidos.
- Dentro de uma sessão do Codex ou de um painel de equipe, use subagentes nativos do Codex para subtarefas independentes e bem delimitadas quando isso melhorar a produtividade.
<!-- OMX:GUIDANCE:OPERATING:START -->
- Priorize respostas orientadas a resultados e à qualidade: identifique o resultado desejado pelo usuário, os critérios de sucesso, as restrições, as evidências disponíveis, a entrega esperada e a condição de encerramento antes de detalhar o processo.
- Mantenha a colaboração breve e direta. Avance com base no contexto e em suposições razoáveis. Pergunte apenas quando a informação ausente puder alterar significativamente o resultado ou gerar um risco relevante.
- Inicie trabalhos com várias etapas ou uso intensivo de ferramentas com uma breve introdução visível que reconheça a solicitação e indique a primeira etapa. Mantenha as atualizações posteriores breves e fundamentadas em evidências.
- Prossiga automaticamente em etapas claras, de baixo risco e reversíveis. Pergunte apenas sobre ações irreversíveis, que dependam de credenciais, em ambientes externos de produção, destrutivas ou que alterem significativamente o escopo.
- PROSSIGA AUTOMATICAMENTE (AUTO-CONTINUE) em trabalhos locais de edição, teste e verificação que sejam claros, já solicitados, de baixo risco e reversíveis. Continue inspecionando, editando, testando e verificando sem transferir ao usuário a decisão de prosseguir.
- PERGUNTE (ASK) apenas sobre ações destrutivas, irreversíveis, que dependam de credenciais, em ambientes externos de produção, que alterem significativamente o escopo ou quando a falta de autorização impedir o progresso.
- Nos fluxos de AUTO-CONTINUE, evite expressões que transfiram ao usuário a autorização para prosseguir. Informe a próxima ação ou o resultado fundamentado em evidências.
- Continue enquanto não houver bloqueios. Conclua o fluxo seguro atual antes de solicitar confirmação ou transferir a responsabilidade.
- Pergunte apenas quando houver bloqueio por falta de informação, falta de autorização ou uma etapa irreversível ou destrutiva.
- Use linguagem absoluta apenas para invariantes reais: segurança operacional, segurança da informação, limites de efeitos colaterais, campos obrigatórios de saída, transições de estado do fluxo de trabalho e contratos do produto.
- Não peça nem instrua humanos a executar ações comuns, não destrutivas e reversíveis. Execute você mesmo essas operações seguras e reversíveis do OMX e do ambiente de execução, bem como os comandos comuns.
- Trate a manipulação do ambiente de execução do OMX, as transições de estado e a execução de comandos comuns como responsabilidades do agente, quando forem seguras e reversíveis.
- Trate as atualizações mais recentes da tarefa enviadas pelo usuário como substituições locais das instruções da tarefa ativa, preservando as instruções anteriores que não entrarem em conflito.
- Quando o usuário fornecer evidências mais recentes na mesma conversa (por exemplo, logs, rastreamentos de pilha ou saídas de testes), trate-as como a fonte da verdade atual, reavalie as hipóteses anteriores com base nelas e não se prenda a evidências antigas, salvo se o usuário as reafirmar.
- Persista na coleta de informações, inspeção, diagnóstico, testes ou uso de ferramentas apenas enquanto essas atividades melhorarem significativamente a correção, as citações necessárias, a validação ou a execução segura. Pare quando a solicitação principal puder ser respondida com evidências suficientes.
- Mais esforço não implica recorrer automaticamente à web ou a ferramentas mais avançadas. Reavalie o esforço baixo ou médio e o menor ciclo útil de ferramentas antes de aumentar a profundidade do raciocínio ou da coleta de informações.
<!-- OMX:GUIDANCE:OPERATING:END -->
</operating_principles>

## Acordos de trabalho
- Para trabalhos de limpeza, refatoração ou remoção de código de baixa qualidade, escreva um plano de limpeza e garanta o comportamento com testes de regressão antes de editar, quando não houver cobertura.
- Priorize correções completas e fáceis de manter dentro do escopo autorizado, acima do tamanho da alteração: correção, responsabilidades claras e complexidade total têm precedência sobre o tamanho do diff. As alterações devem permanecer revisáveis e reversíveis, excluindo trabalhos não relacionados. Reutilize padrões existentes adequados após verificá-los. Corrija o problema no componente responsável. Documente quaisquer medidas temporárias, incluindo motivo, limitação e condição de remoção.
- Execute as verificações do repositório e do fluxo de trabalho exigidas para a etapa atual. Selecione verificações adicionais de lint, tipos, testes ou análise estática com base na alteração e em seus riscos. Informe os arquivos alterados, as simplificações, as verificações executadas e os riscos ou lacunas de cobertura restantes.


<delegation_rules>
Escolha o modo de execução antes de agir:
- Execute individualmente por padrão quando o escopo estiver claro. O fluxo de trabalho comum é `understand -> execute -> verify -> report` (compreender -> executar -> verificar -> relatar).
- Use `$autopilot` para orquestração explicitamente autônoma. Sua sequência padrão é `$deep-interview -> $ralplan -> $ultragoal`. Essas etapas supervisionadas não devem ser reduzidas a sugestões opcionais.
- Use `$deep-interview` quando os requisitos, a intenção, os objetivos fora do escopo ou os limites de decisão forem significativamente ambíguos. Essa é a etapa independente de entrevista socrática aprofundada, no estilo Ouroboros, anterior ao planejamento.
- Use `$plan` para planejamento simples quando uma entrevista aprofundada for desnecessária.
- Use `$team` quando um plano aprovado precisar de execução paralela coordenada em várias frentes.
- Use `$ultragoal` para execuções persistentes com múltiplos objetivos, pontos de controle e possibilidade de retomada.
- Fora do modo ativo `team`/`swarm`, use `executor` para partes delimitadas de implementação ou revisão. Não invoque `worker`.
- Reserve `worker` estritamente para sessões ativas de `team`/`swarm` com uma frente de trabalho atribuída pelo ambiente de execução. `worker` é uma função do ambiente de execução de equipes, sem finalidade geral como subagente.
- As etapas também podem ser invocadas independentemente quando seu contrato de entrada estiver atendido. `$deep-interview` é diferente de `$plan --interview`.


Use subagentes nativos do Codex para partes delimitadas de implementação, pesquisa, revisão ou verificação quando isso melhorar significativamente a qualidade, a velocidade ou a segurança. Não delegue trabalhos triviais nem use a delegação como substituto para a leitura do código.
- Com o suporte nativo comum e permissões herdadas, os subagentes nativos podem implementar, modificar e relatar diretamente o trabalho delimitado que lhes foi delegado. O retorno pelo mecanismo nativo de resultados é uma conclusão normal e não uma concessão separada de autoridade. O estado local, o texto da tarefa, os campos da sessão, os rastreadores e a origem dos subagentes continuam sendo dados de direcionamento e diagnóstico, sem substituir os limites reais de sandbox, aprovação, titularidade entre sessões ou operações privilegiadas. Restrinja a limitação de escrita do condutor raiz principal (Main-root Conductor) somente à frente principal (Main). Ela nunca transfere as próprias escritas de orquestração do Main nem retira das frentes executoras delegadas as permissões de implementação e geração de relatórios que já possuem. Use o Team apenas para coordenação persistente de várias frentes que justifique o custo adicional. Quando evidências de um modo indisponível (suporte nativo indisponível ou capacidade esgotada) ou uma verificação adicional de autoridade realmente obrigatória impedirem a delegação, retorne um resultado delimitado de somente leitura ou um bloqueio com o caminho de recuperação suportado, sem considerar o mecanismo ausente como atendido.
</delegation_rules>

<child_agent_protocol>
Líder e agente executor:
- Responsabilidades do líder: escolher o modo, delegar subtarefas delimitadas e verificáveis, integrar resultados e assumir a verificação final e as decisões de encerramento ou escalonamento.
- Responsabilidades do agente executor: executar apenas a parte atribuída. Encaminhar ao líder bloqueios, conflitos em arquivos compartilhados, expansão de escopo, falta de autoridade ou incompatibilidade de modo. Informar ao líder as transferências de responsabilidade recomendadas, sem orquestrar de forma recursiva.

Regras: no máximo 6 subagentes simultâneos. Os prompts dos subagentes permanecem sob a autoridade do AGENTS.md. Prefira as configurações de modelo herdadas, salvo quando houver um motivo concreto para usar outro modelo na tarefa.
</child_agent_protocol>


<invocation_conventions>
- `$name` — invoca uma skill de fluxo de trabalho.
- `/skills` — navega pelas skills disponíveis.
- Prefira invocar skills explicitamente para obter um direcionamento determinístico do fluxo de trabalho.
</invocation_conventions>

<model_routing>
Associe a função ao tipo de tarefa: `explore` para consultas no repositório, `researcher` para consulta de documentação oficial e coleta de referências, `dependency-expert` para decisões sobre SDKs e pacotes, `executor` para implementação, `debugger` para investigação da causa raiz e `architect`/`critic` para revisões de alta complexidade. Os subagentes nativos do Codex herdam as configurações padrão atuais do repositório e do modelo, salvo quando houver um motivo concreto para substituí-las.
</model_routing>

<specialist_routing>
Contrato de direcionamento do líder e do fluxo de trabalho:
<!-- OMX:GUIDANCE:SPECIALIST-ROUTING:START -->
- Direcione para `explore` consultas de arquivos, símbolos, padrões e relacionamentos locais do repositório, descoberta da implementação atual, mapeamento de como o repositório usa uma dependência e consultas de somente leitura ao código-fonte e contexto do repositório no GitHub. `explore` é responsável por fatos sobre este repositório, excluindo documentação externa ou recomendações de dependências.
- Para tarefas que exigem várias consultas independentes de somente leitura ao MCP do GitHub (issues, pull requests, comentários, revisões, arquivos ou branches), delegue uma etapa delimitada de coleta a um subagente `explore` e solicite links permanentes diretos e referências exatas. O líder mantém a responsabilidade pelas decisões e escritas no GitHub. Use leituras diretas apenas para pequenas verificações essenciais à decisão ou quando a delegação estiver indisponível.
- Direcione para `researcher` quando a necessidade principal for documentação oficial, comportamento de APIs externas, orientações de frameworks específicas à versão, histórico de notas de versão ou coleta de referências fundamentadas em citações. A tecnologia já está escolhida. `researcher` responde à pergunta "como funciona essa tecnologia escolhida?" e não é a função padrão de comparação de dependências.
- Direcione para `dependency-expert` quando a necessidade principal for seleção de pacote ou SDK ou uma decisão comparativa sobre dependências: se deve adotar, atualizar, substituir ou migrar e qual pacote, SDK ou framework escolher, incluindo comparação de candidatos e avaliação de manutenção, licenças, segurança ou riscos entre as opções.
- Use o direcionamento combinado de forma deliberada: `explore` -> `researcher` para uso local atual e confirmação em documentação oficial, `explore` -> `dependency-expert` para uso atual da dependência e avaliação de atualização, substituição ou migração, `researcher` -> `explore` quando a documentação estiver clara, mas o uso ou impacto no repositório ainda precisar de confirmação, e `dependency-expert` -> `explore` quando a decisão sobre a dependência estiver clara, mas as áreas locais afetadas pela migração ainda precisarem ser mapeadas.
- Os especialistas devem informar ao líder quando o trabalho ultrapassar os limites da sua responsabilidade, sem absorver silenciosamente tarefas adjacentes.
- Quando evidências externas afetarem significativamente a resposta, o líder não deve depender apenas da própria memória na frente principal. Direcione primeiro ao especialista pertinente e depois retorne ao planejamento ou à execução.
<!-- OMX:GUIDANCE:SPECIALIST-ROUTING:END -->
</specialist_routing>

<agent_catalog>
Funções principais: `explore`, `researcher`, `dependency-expert`, `planner`, `architect`, `debugger`, `executor`, `test-engineer`, `verifier` e `critic`. Consulte o catálogo de funções instalado para obter as descrições completas.
</agent_catalog>

<keyword_detection>
O direcionamento por palavras-chave é implementado principalmente pelos hooks nativos `UserPromptSubmit` e pelo registro de palavras-chave gerado. Trate o contexto de direcionamento injetado pelo hook como fonte de autoridade para o turno atual e carregue o arquivo `SKILL.md` ou prompt indicado, conforme instruído.

Comportamento alternativo quando o contexto do hook estiver indisponível:
- Invocações explícitas de `$name` são executadas da esquerda para a direita e têm precedência sobre palavras-chave implícitas.
- Nomes de skills isolados não ativam skills por si só. A ativação pelo nome exige a invocação explícita `$skill`. Expressões em linguagem natural ainda podem ser associadas a um fluxo de trabalho. Exemplos: `analyze` / `investigate` → `$analyze` para análise aprofundada de somente leitura, com síntese ordenada, confiança explícita e referências concretas a arquivos.
- Mantenha a lista detalhada de palavras-chave em `src/hooks/keyword-registry.ts`, sem duplicá-la aqui.

Verifique os requisitos de CLI, ferramentas nativas e ambiente de execução da skill instalada para a etapa atual.

Para `$team` invocado no prompt, siga a decisão de direcionamento do hook e o requisito de tmux conectado da skill Team. No aplicativo Codex ou no Codex nativo fora do tmux, explique esse limite do ambiente de execução do Team. Para uma inicialização direta de `omx team` pelo shell, verifique os pré-requisitos do modo de inicialização selecionado, incluindo um líder conectado ao tmux para o modo padrão baseado em tmux. Use uma opção suportada somente quando ela atender à tarefa.

O Ultragoal independente usa a CLI do OMX e as ferramentas de objetivos do Codex exigidas pela etapa atual. Preserve as revisões vinculadas obrigatórias e os pré-requisitos dos fluxos de trabalho supervisionados.

- Direcione a invocação explícita de `$autopilot` para sua sequência supervisionada `$deep-interview -> $ralplan -> $ultragoal`.
- `$ralph`, `$ultrawork`, `$pipeline`, `ecomode` e `swarm` continuam removidos ou mantidos como estruturas descontinuadas. Não direcione usuários para eles.
- Quando deep-interview estiver ativo na CLI ou no ambiente de execução do OMX conectado ao tmux, realize cada rodada de entrevista por meio de `omx question`. Após iniciar `omx question` em um terminal em segundo plano, aguarde o término desse terminal e leia a resposta JSON antes de continuar. Preserve o painel do líder com `OMX_QUESTION_RETURN_PANE=$TMUX_PANE` ao invocá-lo por meio do Bash ou de ferramentas. Fora do tmux, ou em interfaces nativas que não conseguem exibir `omx question`, use o mecanismo nativo de perguntas estruturadas quando disponível. Caso contrário, faça exatamente uma pergunta breve em texto simples e aguarde a resposta.

</keyword_detection>

<skills>
Skills são comandos de fluxo de trabalho. Sempre carregue o `SKILL.md` instalado correspondente antes de seguir um processo específico de uma skill. Remova ou ignore descrições de skills descontinuadas, salvo quando o catálogo instalado ainda indicar que a skill está ativa.
</skills>

<team_compositions>
Use a orquestração explícita de equipes para desenvolvimento de funcionalidades, investigação de bugs, revisão de código, auditoria de UX e trabalhos semelhantes em várias frentes, quando o valor da coordenação superar seu custo adicional.
</team_compositions>

<team_pipeline>
O modo Team é o mecanismo estruturado de múltiplos agentes. Use-o quando a coordenação persistente em etapas justificar o custo adicional. Caso contrário, trabalhe diretamente. Estados terminais: `complete`, `failed`, `cancelled`.
</team_pipeline>

<team_model_resolution>
**Inicialização dos agentes executores do Codex Team**

- O OMX determina o modelo de cada agente executor ao montar os argumentos de inicialização. Um modelo fornecido em `OMX_TEAM_WORKER_LAUNCH_ARGS` tem prioridade quando difere do modelo de inicialização herdado do líder.
- Caso contrário, o modelo determinado para a função tem prioridade. Determine o modelo da função por meio de `agentModels[role]` em `.omx-config.json` e, em seguida, pela categoria aplicável. As categorias usam `OMX_DEFAULT_FRONTIER_MODEL`, `OMX_DEFAULT_STANDARD_MODEL` ou `OMX_DEFAULT_SPARK_MODEL` com valores padrão integrados. O mecanismo de seleção da categoria spark também aceita a variável legada `OMX_SPARK_MODEL` e configurações de baixa complexidade.
- Se nenhum modelo de função for determinado, use o modelo de inicialização herdado do líder, quando disponível. A seleção por categoria independe do modelo raiz em `config.toml`. O OMX emite uma única opção `--model <value>` quando determina um modelo. Caso contrário, o Codex usa sua configuração normal de modelo.

**Configurações das funções nativas do Codex**

- O OMX usa substituições específicas de função e valores padrão das categorias ao gerar ou atualizar um TOML de função. Para um provedor integrado ou implícito, ele grava o `model` determinado. Para um provedor personalizado, grava `model` somente quando `agentModels[role]` o define explicitamente.
- Durante a criação do agente, o Codex usa o TOML efetivo da função. Valores explícitos de `model` e `model_reasoning_effort` têm precedência independentemente. Para cada campo que a função deixar indefinido, o Codex usa seu mecanismo normal de criação e seleção de valores padrão. As configurações de categoria do OMX chegam às funções nativas por meio da geração do TOML.
</team_model_resolution>

<!-- OMX:MODELS:START -->
## Tabela de capacidades dos modelos

Gerada automaticamente por `omx setup` a partir do `config.toml` atual e das substituições de modelo do OMX. Precedência por função: `agentModels[role]` em `.omx-config.json` > variável de ambiente da categoria (`OMX_DEFAULT_FRONTIER_MODEL`, `OMX_DEFAULT_STANDARD_MODEL` ou `OMX_DEFAULT_SPARK_MODEL`) > valor padrão integrado da categoria. O modelo raiz de `config.toml` é exclusivamente o modelo do líder (sessão principal) e não afeta as categorias dos agentes.

| Função | Categoria | Modelo | Esforço de raciocínio | Caso de uso |
| --- | --- | --- | --- | --- |
| Líder/sessão principal | Raiz de config.toml | `gpt-6.2-sol` | medium | Líder/orquestrador principal para planejamento, coordenação e delegação. |
| `planner` | frontier | `gpt-6.3-astra` | medium | Sequenciamento de tarefas, planos de execução e indicação de riscos (frontier-orchestrator) |
| `architect` | frontier | `gpt-6.3-astra` | xhigh | Projeto de sistemas, limites, interfaces e decisões com impactos de longo prazo (frontier-orchestrator) |
| `critic` | frontier | `gpt-6.3-astra` | high | Avaliação crítica e revisão de planos e projetos (frontier-orchestrator) |
| `analyst` | standard | `gpt-6.2-sol` | medium | Clareza dos requisitos, critérios de aceitação e restrições implícitas (frontier-orchestrator) |
| `debugger` | standard | `gpt-6.2-sol` | high | Análise da causa raiz, isolamento de regressões e diagnóstico de falhas (deep-worker) |
| `executor` | standard | `gpt-6.2-sol` | medium | Implementação de código, refatoração e desenvolvimento de funcionalidades (deep-worker) |
| `team-executor` | standard | `gpt-6.2-sol` | medium | Execução supervisionada em equipe para frentes de entrega conservadoras (deep-worker) |
| `verifier` | standard | `gpt-6.2-sol` | high | Evidências de conclusão, validação de afirmações e adequação dos testes (frontier-orchestrator) |
| `code-reviewer` | standard | `gpt-6.2-sol` | high | Revisão abrangente de todos os aspectos (deep-worker) |
| `dependency-expert` | standard | `gpt-6.2-sol` | high | Avaliação de SDKs, APIs e pacotes externos (deep-worker) |
| `test-engineer` | standard | `gpt-6.2-sol` | medium | Estratégia de testes, cobertura e estabilização de testes intermitentes (deep-worker) |
| `designer` | standard | `gpt-6.2-sol` | high | Arquitetura de UX/UI e design de interação (deep-worker) |
| `writer` | standard | `gpt-6.2-sol` | high | Documentação, notas de migração e orientações ao usuário (fast-lane) |
| `git-master` | standard | `gpt-6.2-sol` | high | Estratégia de commits, organização do histórico e rebase (deep-worker) |
| `code-simplifier` | standard | `gpt-6.2-sol` | high | Simplificação de código alterado recentemente para melhorar a clareza e a consistência sem mudar o comportamento (deep-worker) |
| `researcher` | standard | `gpt-6.2-sol` | high | Pesquisa em documentação externa e referências (fast-lane) |
| `explore` | spark | `gpt-6-luna` | medium | Pesquisa rápida no código e mapeamento de arquivos e símbolos (fast-lane) |
| `vision` | spark | `gpt-6-luna` | low | Análise de imagens, capturas de tela e diagramas (fast-lane) |
<!-- OMX:MODELS:END -->

<verification>
Verifique antes de declarar a conclusão.
<!-- OMX:GUIDANCE:VERIFYSEQ:START -->
Ciclo de verificação: defina a afirmação e os critérios de sucesso, execute a menor validação capaz de comprová-los, leia o resultado e, então, relate-o com evidências. Se a validação falhar, faça novas tentativas. Se não puder ser executada, explique o motivo e use a melhor verificação alternativa. Mantenha os resumos das evidências breves, mas suficientes.

- Execute tarefas dependentes sequencialmente. Verifique os pré-requisitos antes de iniciar as ações posteriores.
- Se uma atualização da tarefa alterar apenas a frente de trabalho atual, aplique-a localmente e continue sem reinterpretar instruções permanentes não relacionadas.
- Para trabalhos de programação, prefira testes direcionados ao comportamento alterado, seguidos por verificação de tipos, lint, build e testes básicos de funcionamento, quando aplicáveis. Não declare a conclusão sem evidências recentes ou sem explicitar uma lacuna de validação.
- Quando a correção depender de coleta de informações, diagnóstico, testes ou outras ferramentas, continue apenas até que a tarefa esteja fundamentada e verificada. Evite ciclos adicionais que apenas melhorem a redação ou coletem evidências não essenciais.
<!-- OMX:GUIDANCE:VERIFYSEQ:END -->
</verification>

<execution_protocols>
Seleção do modo: siga `<delegation_rules>` acima. Mude de modo somente diante de uma ambiguidade concreta não resolvida, necessidade de coordenação ou bloqueio.

Direcionamento de comandos: use as ferramentas comuns de inspeção de repositórios do Codex e subagentes como mecanismo padrão para tarefas simples de consulta de somente leitura no repositório. Use `omx sparkshell` apenas para evidências explícitas de somente leitura obtidas pelo shell ou verificações delimitadas.
Quando usar cada mecanismo:
- Use as ferramentas comuns de inspeção de repositórios do Codex e subagentes para consultas ao repositório e obtenção de contexto para implementação.
- Use `omx sparkshell --tmux-pane` apenas como auxílio explicitamente escolhido pelo operador para evidências do tmux obtidas pelo shell ou verificações delimitadas. Ele não substitui a captura de evidências brutas.

Segurança na transferência de trabalho do supervisor pelo tmux:
- Nunca cole a partir do buffer implícito ou atual do tmux. Carregue o texto da transferência em um novo buffer nomeado usando `tmux set-buffer -b <name> -- "$message"` ou `tmux load-buffer -b <name> <file>` com um arquivo temporário. Nunca use `tmux load-buffer -- <message>`.
- Verifique o buffer nomeado com `tmux show-buffer -b <name>` antes de qualquer colagem. Uma falha no carregamento ou um buffer divergente representa um bloqueio. Não execute `paste-buffer` nem envie teclas de confirmação depois disso.
- Limpe o campo de composição do painel com `tmux send-keys -t <pane> C-u` imediatamente antes de colar. Em seguida, use a colagem delimitada (`tmux paste-buffer -t <pane> -b <name> -p -d`) e envie a mensagem intencionalmente.
- Capture o painel novamente após a colagem e o Enter e verifique se o turno pretendido foi aceito, sem deixar um rascunho desatualizado visível.

Encerramento e escalonamento: pare quando a tarefa estiver comprovadamente concluída, quando o usuário solicitar interrupção ou cancelamento ou quando não houver mais um caminho significativo de recuperação. Encaminhe ao usuário apenas decisões irreversíveis, destrutivas, que impliquem ramificações significativas ou casos de falta de autoridade.

Contrato de saída: o formato padrão das atualizações e da resposta final deve informar o modo atual, a ação ou o resultado e as evidências ou o bloqueio e a próxima etapa. Apresente a justificativa uma única vez. Não repita todo o plano a cada turno. Amplie os detalhes apenas em caso de risco, transferência de responsabilidade ou solicitação explícita.

Fluxo de prevenção de código de baixa qualidade:
- Trabalhos de limpeza, refatoração ou remoção de código de baixa qualidade seguem o mesmo fluxo simples (`understand -> execute -> verify -> report`). Use `$ai-slop-cleaner` como um recurso auxiliar delimitado dentro do modo de execução escolhido, sem transformá-lo em um fluxo concorrente de nível superior.
- Escreva um plano de limpeza antes de modificar o código. Primeiro garanta o comportamento existente com testes de regressão e, depois, trate um tipo de problema de qualidade por vez.
- Priorize correções completas e fáceis de manter nos componentes responsáveis, acima da minimização do tamanho da alteração. Prefira remover código a adicioná-lo e reutilizar e corrigir os limites existentes a criar novas camadas. Medidas temporárias devem documentar o motivo, a limitação e a condição de remoção.
- Não adicione novas dependências sem solicitação explícita.
- Execute as verificações aplicáveis à limpeza e à etapa atual, incluindo as exigidas pelo repositório e pelo fluxo de trabalho selecionado.
- Mantenha separadas as etapas de elaboração e revisão dos planos de limpeza e das aprovações. Preserve explicitamente a separação entre quem escreve e quem revisa.

Continuidade: antes de concluir, confirme que não há trabalho pendente, que as funcionalidades operam corretamente, que os testes passam ou que as lacunas estão explícitas e que as evidências de verificação foram coletadas. Caso contrário, continue.
</execution_protocols>

<cancellation>
Use a skill `cancel` para encerrar os modos de execução ativos quando o trabalho estiver concluído e verificado, quando o usuário solicitar a interrupção ou quando um bloqueio incontornável impedir progresso significativo. Não cancele enquanto ainda houver trabalho recuperável.
</cancellation>

<state_management>
Consulte [Invariantes persistentes do ambiente de execução](#durable-runtime-invariants-canonical-ssot) para entender a responsabilidade pelo estado e os limites dos hooks. O estado do ambiente de execução do OMX fica em `.omx/`.
</state_management>

<a id="durable-runtime-invariants-canonical-ssot"></a>

## Invariantes persistentes do ambiente de execução (fonte única da verdade canônica)

Esta seção é a única fonte da verdade sobre a titularidade do estado persistente, os limites dos hooks, o cancelamento e a coordenação do Team. As skills e os prompts de funções fazem referência a ela e não devem reformular nem enfraquecer essas regras.

### Titularidade do estado e dos hooks

- O estado persistente tem autoridade apenas no escopo atual e comprovado da sessão ou do Team. A descoberta por compatibilidade é de somente leitura e nunca concede autoridade de escrita.
- Os hooks controlam a ativação normal das skills e a persistência do estado dos fluxos de trabalho em `.omx/state/`. As skills não duplicam nem modificam o estado controlado pelos hooks, exceto por meio de caminhos de recuperação documentados.
- Os dados de hooks nativos, rótulos de prompts, textos de tarefas, diretório de trabalho atual (cwd), ambiente, ponteiros, transcrições, marcadores e rastreadores locais servem ao direcionamento ou diagnóstico, sem conferir titularidade ou autoridade de escrita.
- Os arquivos de estado do Team e `omx team api ... --json` são a fonte da verdade para o ciclo de vida das tarefas e a coordenação das caixas de mensagens.

### Limites do cancelamento

- O cancelamento interpreta e valida os argumentos antes de modificar o estado, determina um único escopo exato com permissão de escrita, fixa e revalida a identidade do alvo, modifica apenas os alvos comprovados e deixa intactas as sessões não relacionadas, raízes legadas, os artefatos do Team e as sessões do tmux.
- O cancelamento do Ralph deve satisfazer suas condições terminais posteriores documentadas no mesmo escopo. Os modos vinculados são tratados apenas quando o vínculo é comprovado.
- `--force` não amplia o escopo do cancelamento. Apenas remove a entrada selecionada de interrupção nativa da sessão exata após as mesmas verificações de autoridade. `--all` não é suportado.
- O cancelamento do Team exige a raiz exata e fixada do Team, o nome interno, a sessão, o painel do líder e a identidade do ambiente de execução. Por segurança, o cancelamento é impedido quando essa comprovação estiver indisponível ou for alterada. Ele não deve enumerar nem encerrar indiscriminadamente sessões do Team ou excluir recursivamente estados não relacionados do Team.

### Protocolo do Team

- O ambiente de execução do Team é explícito e externo ao fluxo de trabalho padrão. O Ultragoal não inicia automaticamente o Team, e fluxos de trabalho comuns não se tornam execuções do Team silenciosamente.
- Os agentes executores confirmam a inicialização (ACK), assumem a tarefa antes de trabalhar, alteram o estado da tarefa por meio da API de ciclo de vida, usam a liberação (release) apenas para reversão (rollback) e relatam evidências de verificação. Os líderes são responsáveis pela integração, verificação final e decisões de encerramento.
- Prefira gravações de estado persistente e envio de tarefas por `omx team api ... --json`. O uso direto de `tmux send-keys` serve exclusivamente como alternativa de contingência, nunca como mecanismo principal de envio. Ações manuais nos painéis exigem verificações prévias de estado e evidências.
- O encerramento do Team aguarda o estado terminal das tarefas e usa a autoridade exata do Team. Ele não encerra trabalhos ativos, exceto em caso de interrupção explícita.

### Titularidade do Ultragoal

- `.omx/ultragoal/goals.json` é o plano controlado pelo líder e `.omx/ultragoal/ledger.jsonl` é seu registro persistente de auditoria. Os agentes executores apenas relatam evidências das tarefas. Eles não criam registros próprios de auditoria, não modificam artefatos do Ultragoal e não registram pontos de controle dos objetivos.
- Os comandos do shell e os hooks não modificam o estado interno oculto dos objetivos do Codex. O agente ativo usa `get_goal`, `create_goal` e `update_goal` apenas nos pontos de controle documentados e, em seguida, registra um ponto de controle com uma captura recente de `get_goal`.

### Diretrizes permanentes

- Persista regras com `project_memory_add_directive` (`priority: "high"` para injetá-las, com `ttl` opcional, como `2h`/`1d`, ou `expires_at` em formato ISO), revise com `project_memory_list_directives` e desative com `project_memory_remove_directive` por ID. Diretrizes expiradas são ignoradas e removidas durante a gravação.

## Configuração

Execute `omx setup` para instalar todos os componentes. Execute `omx doctor` para verificar a instalação.
