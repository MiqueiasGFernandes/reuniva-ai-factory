# Mapa de domínio e decisões do Reuniva

Este mapa orienta o trabalho entre produto, API e futuras interfaces. Resume o comportamento descrito nas especificações locais, com referências para verificar detalhes, vigência e implementação. A Constituição estabelece os princípios transversais e as Issues do GitHub determinam o escopo corrente das entregas.

## Conceitos e relações

| Conceito | Regra de domínio relevante |
| --- | --- |
| Organização (igreja ou tenant) | Unidade autônoma de dados e permissões. A conclusão do cadastro exige identificação própria, rol inicialmente vazio e primeira administração designada. |
| Conta de acesso | Identidade autenticável. Sua criação e a autenticação são independentes da existência de um vínculo organizacional ou de uma ficha de membro. |
| Sessão | Credencial da conta autenticada com prazo e revogação. A autorização organizacional é avaliada em cada operação, inclusive em sessões já abertas. |
| Vínculo organizacional | Relação de uma conta com uma igreja. Encerrar o vínculo encerra as permissões concedidas por ele. O retorno exige novo vínculo e concessões. |
| Autoridade administrativa | Autoriza atos administrativos na organização, dentro dos poderes concedidos. A leitura e a manutenção das fichas exigem a permissão aplicável. |
| Permissão de consulta do rol | Autoriza acessar os campos permitidos na igreja da concessão. |
| Permissão de manutenção do rol | Autoriza consulta, cadastro e correção das fichas, independentemente da autoria da ficha. Não concede autoridade administrativa para delegar acessos. |
| Ficha de membro e rol | Registro da secretaria da igreja, independente da identidade de acesso. Dados de filiação religiosa exigem proteção de dados pessoais sensíveis. |

## Jornadas e decisões

| Jornada | Comportamento especificado | Fonte na API |
| --- | --- | --- |
| Cadastro organizacional | Solicitação do representante autenticado, retomada e correção enquanto válida, conclusão com primeiro administrador e preservação de idempotência e sigilo. | [Spec 001](../worktrees/reuniva-api/specs/001-register-organization/spec.md) |
| Primeira administração | Confirmação explícita da conta solicitante autenticada. Cadastro concluído e poderes iniciais habilitados conjuntamente; a primeira designação não se repete. | [Spec 002](../worktrees/reuniva-api/specs/002-designate-first-admin/spec.md) |
| Login e logout | Conta ativa pode iniciar sessão sem vínculo. Respostas de credenciais inválidas são equivalentes. O logout confirmado invalida a sessão atual para novas operações. | [Spec 003](../worktrees/reuniva-api/specs/003-user-auth/spec.md), [Spec 004](../worktrees/reuniva-api/specs/004-encerrar-sessao/spec.md) |
| Autorização do rol | Cada operação valida identidade, vínculo e permissão na igreja. Consulta e manutenção possuem concessões próprias. As tentativas cruzadas devem preservar o sigilo. | [Spec 005](../worktrees/reuniva-api/specs/005-acesso-rol-igreja/spec.md) |
| Convite para igreja | A emissão não revela se o e-mail tem conta. Aceite exige conta ativa autenticada correspondente, posse do link, validade e autoridade vigente de quem convidou. Vínculo e permissões são ativados atomicamente. | [Spec 006](../worktrees/reuniva-api/specs/006-gestao-vinculos/spec.md), [ADR de convites organizacionais](../worktrees/reuniva-api/specs/006-gestao-vinculos/adr-001-gestao-de-convites.md) |
| Encerramento do vínculo | Revogação imediata para novas operações protegidas na igreja afetada, inclusive para sessões existentes. A última administração ativa deve ser preservada inclusive em concorrência. | [Spec 006](../worktrees/reuniva-api/specs/006-gestao-vinculos/spec.md), [Spec 007](../worktrees/reuniva-api/specs/007-revogar-acesso-organizacao/spec.md) |
| Criação da conta | Convite de conta realiza a verificação da identidade sem conceder vínculo ou alterar credenciais de conta existente. O fluxo de conta tem finalidade distinta do convite organizacional. | [Spec 008](../worktrees/reuniva-api/specs/008-criar-conta-acesso/spec.md), [ADR de convites](../worktrees/reuniva-api/specs/006-gestao-vinculos/adr-001-gestao-de-convites.md) |
| Recuperação de acesso | Resposta pública equivalente para e-mail válido, entrega assíncrona, link único vigente por 30 minutos. Atualização de senha, consumo do link e revogação das sessões ocorrem atomicamente. Vínculos e permissões são preservados. | [Spec 009](../worktrees/reuniva-api/specs/009-recuperar-acesso/spec.md), [ADR de entrega](../worktrees/reuniva-api/specs/009-recuperar-acesso/adr-recovery-delivery.md) |

A regra de autorização deve ser considerada em propostas de UX, contratos HTTP, persistência, cache, arquivos e jobs. O conteúdo da auditoria precisa ser compatível com cada operação: consulte a spec correspondente para saber quais efeitos exigem atomicidade com auditoria e quais registram aviso se houver falha recuperável.

## Integração técnica

- O ADR de convites organizacionais separa convite de conta e convite de igreja, preserva a vigência do convite anterior durante falhas na troca e exige idempotência e retomada segura de entregas.
- O ADR de recuperação persiste a intenção de envio antes da resposta HTTP, usa worker e chave HMAC versionada para repetir a entrega com o mesmo token, mantém apenas seu resumo no armazenamento e conserva a validade original.
- A [Constituição](../.specify/memory/constitution.md) e os [padrões de engenharia](padroes-engenharia.md) registram responsabilidades de domínio, casos de uso, ports, adapters e regras de persistência, tempo, segurança, logs e contratos.

## Limites e verificação de vigência

O piloto e as jornadas integradas devem ser planejados a partir do [PRD](prd-piloto-secretaria.md), das Issues atuais e das specs sobrepostas. O checkout da API também contém o ADR-002 de aceite independente da ORG-003, ainda fora do controle de versão no inventário feito durante a migração. Ele registra que o aceite da ORG-003 termina com autenticação, vínculo e permissões, enquanto a primeira ficha pertence à MEM-001. Consulte as Issues #23 e #6, o PR #33 e o roteiro de validação da spec 006 antes de usar esse registro como escopo vigente.

As referências são requisitos e decisões documentadas. Para afirmar que uma jornada está disponível, verifique a implementação, os testes, o SHA integrado e o estado do ambiente correspondente.
