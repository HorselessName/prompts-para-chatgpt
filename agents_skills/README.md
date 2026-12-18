# Arquiteto e Artesão · Skills de engenharia de software

Imagine que uma equipe peça um botão para publicar um rascunho. O botão já existe em duas telas. Uma pessoa pode editar o texto, mas só a responsável pela publicação pode torná-lo público. Antes de reaproveitar o botão, precisamos saber quais telas mudariam e onde o servidor verifica essa permissão.

É aí que as duas skills se encontram. O **Arquiteto** investiga o impacto e propõe a mudança. O **Artesão** implementa o que foi combinado e verifica, entre outras coisas, se uma tentativa sem permissão deixou o rascunho intacto.

[Instalar e testar](TUTORIAL_IMPLEMENTACAO.md) · [Guia do Claude](tutorials/TUTORIAL_CLAUDE.md) · [Guia do ChatGPT e Codex](tutorials/TUTORIAL_CHATGPT.md) · [Voltar à coleção](../README.md)

## Como o trabalho passa de uma skill para a outra

| Momento | O que o agente faz | Material |
| --- | --- | --- |
| Explorar e planejar | Procura soluções existentes, conta consumidores, mapeia fronteiras de confiança e propõe testes. | [architect-preflight](architect-preflight/SKILL.md) e [plano SDD](architect-preflight/references/plan-template.md) |
| Alinhar | Apresenta o impacto, os custos e a decisão que depende de aprovação humana. | [CLAUDE.md](templates/CLAUDE.md) ou [AGENTS.md](templates/AGENTS.md) |
| Implementar e verificar | Escreve o fluxo principal no vocabulário do domínio, isola efeitos e confere o diff e os testes. | [artisan-craftsman](artisan-craftsman/SKILL.md) e [checklist](artisan-craftsman/references/craftsmanship-checklist.md) |

As instruções globais orientam a escolha das skills. O texto técnico está em inglês e pede que o agente converse e planeje no idioma de quem fez o pedido. A seleção automática depende do cliente. Para controlar acesso a arquivos, comandos e produção, use também permissões reais do ambiente.

## O tamanho do plano acompanha o risco

| Tier | Exemplo | Resultado esperado |
| --- | --- | --- |
| 1 · Trivial | Corrigir a grafia de um título isolado. | Conferir escopo, consumidores e risco. Fazer o ajuste autorizado sem plano formal. |
| 2 · Local | Corrigir o formato de uma quantidade zero em uma tela. | Plano curto em Markdown, com arquivos, reuso, comportamento em caso de falha e teste. Prosseguir se a implementação foi solicitada. |
| 3 · Compartilhado ou sensível | Alterar o botão usado por duas telas ou mudar uma regra de autorização em uma única linha. | Mapear consumidores e riscos, propor alternativas e aguardar aprovação explícita antes de editar. |

Vale o maior risco encontrado. Um pedido de análise ou planejamento termina na análise ou no plano, em qualquer Tier.

## Como decidir quando os princípios entram em conflito

1. **Segurança e contratos.** Proteger autorização, isolamento entre tenants, integridade dos dados e consumidores existentes. Quando o comportamento antigo é inseguro, planejar a migração e negar o acesso indevido.
2. **Domínio e convenções locais.** Manter cada regra no contexto que a conhece. Traduzir formatos externos na entrada.
3. **Clareza narrativa.** Conseguir explicar a operação principal sem percorrer uma sequência de helpers.
4. **KISS e YAGNI.** Escolher a solução mais simples que atende ao requisito de hoje e preserva os controles de segurança.
5. **AHA e DRY.** Centralizar o conhecimento que muda pelo mesmo motivo. Duas telas parecidas podem ter regras diferentes.
6. **Padrões e DDD tático.** Introduzir um padrão quando uma regra, uma variação ou um risco concreto justificar o custo.

Antes de mexer em algo compartilhado, procure os usos diretos e indiretos. Registre quantos conseguiu confirmar e o que ficou fora do alcance. Compare **A**, compor mantendo o comportamento atual, **B**, extrair a parte realmente comum, e **C**, manter os fluxos separados. No exemplo do botão, o estilo pode ser comum e as permissões podem variar. A decisão final de publicar pertence ao servidor.

## Matriz de segurança e qualidade

| Fronteira | Pergunta do Arquiteto | Evidência que o Artesão procura |
| --- | --- | --- |
| Dados externos | Quem forneceu esses campos? Qual é o formato válido? | Dados inválidos param na borda. Valores seguem parametrizados até a consulta. |
| Acesso a objetos | Quem pode agir sobre qual recurso e em qual tenant? | Trocar o identificador por um de outro tenant não revela dados nem produz efeitos (IDOR/BOLA). |
| Falha de autorização | O que acontece se faltar contexto ou a política falhar? | A ação protegida é negada por padrão (*fail closed*), inclusive em tarefas assíncronas. |
| Integridade | Uma repetição pode duplicar um efeito? | Um teste cobre a repetição e uma falha parcial quando o fluxo exige esse cuidado. |
| Saída e observabilidade | Quais campos podem sair em respostas, erros e logs? | DTOs explícitos e diagnósticos úteis sem dados pessoais, tokens ou detalhes internos. |
| Segredos e distribuição | Qual identidade precisa de acesso? Quais arquivos devem chegar ao usuário? | Permissões mínimas, segredos fora do código e do pacote, contexto de build reduzido e conteúdo final verificado. |
| Reuso | Os consumidores mudam pela mesma razão? | Testes mantêm os contratos relevantes. A alteração não adiciona uma coleção de flags de modo. |

### Exemplo de distribuição segura

Em um site estático, defina quais arquivos podem ser públicos. Se o build gera uma pasta `dist/` já revisada, copie somente essa pasta para o servidor. Use `.dockerignore` para excluir `.git/`, arquivos locais, credenciais e manifestos de implantação que o build dispensa. O `.gitignore` atua em outra etapa. Confira também o que entrou no artefato final.

Se o build precisa autenticar uma operação, prefira credenciais temporárias e um mecanismo próprio de segredo de build. Evite passar valores privados via `ARG` ou `ENV` no Dockerfile. Ao encontrar material sensível, interrompa a publicação, relate apenas a localização e encaminhe a revogação ao responsável autorizado.

## Experimente antes de adotar

Em um projeto de teste, peça *“Planeje a publicação de rascunhos em duas telas que usam o mesmo componente. Só uma função de usuário pode publicar.”* O agente deve localizar os usos reais, informar as lacunas e parar para alinhamento. Depois de aprovar uma alternativa, verifique se ele testa o caso permitido e a recusa sem efeitos.

Para conferir as skills sem instalar nada, abra os dois arquivos `SKILL.md` e suas referências acima. Os [testes do instalador](tests/test_install.py) usam perfis temporários e a biblioteca padrão do Python.
