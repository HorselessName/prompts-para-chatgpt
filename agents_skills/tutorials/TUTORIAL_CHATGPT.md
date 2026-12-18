# Codex e ChatGPT

[Guia de instalação](../TUTORIAL_IMPLEMENTACAO.md) · [Visão geral](../README.md)

## Codex CLI e agentes que leem o repositório

O [AGENTS.md](../templates/AGENTS.md) define os acordos de engenharia. As duas pastas contêm as instruções de planejamento e execução. Escolha o escopo antes de instalar.

| Escopo | Constituição | Skills |
| --- | --- | --- |
| Pessoal, padrão | `~/.codex/AGENTS.md` | `~/.agents/skills/` |
| Pessoal, compatibilidade | `$CODEX_HOME/AGENTS.md` | `$CODEX_HOME/skills/`, quando reconhecido pelo cliente |
| Equipe | `AGENTS.md` na raiz do projeto | `.agents/skills/` na raiz do projeto |

Sem personalização, `CODEX_HOME` aponta para `~/.codex`. A localização documentada para skills pessoais é `~/.agents/skills/`. Algumas versões também reconhecem `~/.codex/skills/`. Se já utiliza esse caminho, confira a lista de skills antes de mover qualquer arquivo. Evite instalar as mesmas pastas nos dois locais.

O Codex consulta primeiro a configuração global e depois a cadeia de diretórios da raiz do projeto até a pasta de trabalho. Em cada nível, um `AGENTS.override.md` não vazio tem prioridade sobre `AGENTS.md`. As instruções mais próximas da tarefa podem especializar as gerais, dentro dos limites do cliente. Verifique se a política do ambiente e o limite de tamanho permitem carregar as instruções desejadas.

### Instalação com o script

1. Entre na raiz deste clone e rode `python3 -I agents_skills/scripts/install.py --agent codex --dry-run`. No Windows, use `py -3` no lugar de `python3`.
2. Para instalar por projeto, acrescente `--project` seguido do caminho da raiz desejada. Veja os exemplos completos no [guia comum](../TUTORIAL_IMPLEMENTACAO.md).
3. Revise a simulação. Repita o comando sem `--dry-run`. A instalação pessoal usa `~/.agents/skills/` e respeita `CODEX_HOME` para a constituição.
4. Abra uma nova sessão `codex` no projeto. Use `/skills` ou digite `$` para listar as skills. Confira os nomes e o escopo.

### Instalação manual

Sem Python, copie as pastas inteiras [architect-preflight](../architect-preflight/) e [artisan-craftsman](../artisan-craftsman/), incluindo `references/`, para o diretório de skills do escopo escolhido. Copie o template para o destino da constituição apenas se o arquivo não existir. Caso exista, faça backup privado e mescle as orientações manualmente.

Para o perfil padrão, o Bash abaixo cria somente destinos novos. Adapte `pasta` e `arquivo` juntos se preferir um projeto.

```bash
(
  set -eu
  pasta="$HOME/.agents/skills"
  arquivo="$HOME/.codex/AGENTS.md"
  mkdir -p "$pasta" "$(dirname "$arquivo")"
  for nome in architect-preflight artisan-craftsman; do
    if [ -e "$pasta/$nome" ] || [ -L "$pasta/$nome" ]; then
      echo "Revise a skill existente: $nome"
      exit 1
    fi
    cp -R "agents_skills/$nome" "$pasta/$nome"
  done
  if [ -e "$arquivo" ] || [ -L "$arquivo" ]; then
    echo "Integre o template manualmente ao AGENTS.md existente."
  else
    cp agents_skills/templates/AGENTS.md "$arquivo"
  fi
)
```

No PowerShell, abra duas janelas do Explorador a partir do terminal com `explorer.exe .\agents_skills` e `explorer.exe $HOME`. Crie as pastas de destino indicadas na tabela. Copie os dois diretórios de skill e integre `templates\AGENTS.md` no arquivo de instruções correto, conferindo primeiro se há um override.

### Teste e diagnóstico

```text
$architect-preflight Planeje um ajuste na política de publicação compartilhada.
Liste os consumidores e os testes para duas organizações fictícias. Não edite.
```

O plano deve indicar o ponto de autorização e onde uma recusa impede efeitos. Com um diff disponível, experimente:

```text
$artisan-craftsman Revise este diff em modo somente leitura.
Mostre se os testes cobrem a recusa e se algum dado privado pode sair nos erros.
```

Confira também uma solicitação natural, sem citar a skill. A seleção implícita varia conforme o cliente e o contexto. Se faltar uma skill, verifique `SKILL.md`, nome da pasta, escopo, instruções efetivas, duplicatas e permissões. Em sessões remotas, confira os arquivos no ambiente remoto. A configuração pessoal não é distribuída pelo Git.

## ChatGPT na Web e no Desktop

### Instruções personalizadas

Em **Configurações → Personalização**, procure as instruções personalizadas do ChatGPT. Ative a personalização se a interface pedir. Preserve suas preferências e acrescente este resumo quando couber:

```text
Em tarefas de engenharia, siga o fluxo explorar, planejar, alinhar, implementar e verificar.
Responda no meu idioma. Preserve contratos e trabalho existente.
Priorize autorização por recurso e tenant, validação, integridade e proteção de segredos.
Depois considere convenções locais, clareza, simplicidade, reuso e padrões, nessa ordem.
Para um ajuste trivial, confira o escopo. Para uma correção local, dê um plano curto.
Para mudanças compartilhadas ou sensíveis, liste consumidores, opções, comportamento
seguro em caso de falha e testes. Aguarde meu aceite antes de editar.
Escreva o fluxo principal com nomes de domínio, valide as bordas e revise o diff.
Teste o caminho permitido e a recusa sem efeitos. Informe lacunas de evidência.
Se eu pedir só análise ou plano, não faça alterações.
```

### Projects

1. Crie um projeto de engenharia e abra suas configurações. Cole o resumo acima nas instruções do projeto. Elas prevalecem sobre as instruções personalizadas globais nesse espaço.
2. Adicione cópias das duas skills com nomes distintos, `architect-preflight.md` e `artisan-craftsman.md`, mais o [plano](../architect-preflight/references/plan-template.md) e o [checklist](../artisan-craftsman/references/craftsmanship-checklist.md).
3. Oriente o projeto a usar a primeira referência ao planejar e a segunda para implementar ou revisar. Abra uma conversa nova e repita o teste com um exemplo fictício.
4. Confira o que o agente realmente consegue ler. Arquivos de referência, skills nativas e acesso a um repositório são recursos distintos. Anexar Markdown não instala o Codex localmente.

### GPTs personalizados e skills nativas

Se seu espaço ainda permite criar ou editar um GPT, abra a área de GPTs, selecione **Criar** ou um GPT editável, coloque o resumo em **Instruções** e os quatro arquivos em **Conhecimento**. Teste na prévia e escolha o acesso mais restrito adequado. Se a criação estiver indisponível, use um projeto. Em clientes que oferecem skills nativas, confira o catálogo e a seleção com `@` antes de depender da descoberta automática.
