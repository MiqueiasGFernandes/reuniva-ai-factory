---
name: changes-review
description: Revisa alterações do Reuniva nas frentes de qualidade, segurança, arquitetura e manutenção usando as funções nativas do Oh My Codex.
---

# Revisão de alterações do Reuniva

Use quando o usuário solicitar a revisão de alterações locais, de uma branch ou de um PR do Reuniva. Identifique o repositório, seu checkout ou worktree, base e revisão Git. Sem indicação de base, revise as alterações locais em relação a `HEAD`, incluindo arquivos novos relevantes.

Leia as instruções do projeto, a Constituição canônica, a especificação aplicável e o [guia de revisão do Reuniva](../../../docs/revisao-reuniva.md). Preserve os contratos de execução e roteamento de funções do AGENTS.md e da skill `$code-review` quando ela estiver ativa.

Em contexto de delegação nativa disponível, distribua as quatro especialidades em paralelo ou em rodadas conforme a capacidade. Forneça o mesmo escopo, base, revisão Git, caminhos, critérios de aceite e a seção pertinente do guia de revisão a todos os especialistas.

| Especialidade | Função nativa | Responsabilidade |
| --- | --- | --- |
| Qualidade | `test-engineer` | Executar testes aplicáveis e verificar confiabilidade e cobertura dos critérios de aceite. |
| Segurança | `code-reviewer` | Aplicar o prompt de segurança, verificar vulnerabilidades, dados, permissões, isolamento e dependências. |
| Arquitetura | `architect` | Revisar limites, direção das dependências e consistência do desenho. |
| Manutenção | `code-reviewer` | Revisar corretude, regressões, compatibilidade, legibilidade e complexidade. |

Use `agent_type` com a função nativa instalada e informe a especialidade no contexto da tarefa. As duas análises de `code-reviewer` têm focos distintos. A revisão trabalha em leitura, com recursos de teste isolados. Se não houver capacidade de delegação, faça as verificações locais possíveis e registre as especialidades que não tiveram revisão independente.

Integre os resultados, consolide duplicidades e confirme os achados com evidências. Priorize por impacto, indicando arquivo e linha, condição concreta e correção sugerida. Distinga defeitos confirmados, riscos, lacunas de testes e problemas preexistentes. Informe comandos e resultados, incluindo verificações pendentes. Aplique correções somente se também solicitadas.

Para entrega de Issue autorizada, repita as verificações e a revisão para cada SHA candidato alterado, conforme `$feature-harness`.
