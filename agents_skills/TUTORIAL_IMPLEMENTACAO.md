# Instale as skills de engenharia

Escolha um cliente e um escopo. A instalação **pessoal** acompanha você em seus projetos locais. A instalação **por projeto** permite revisar as regras junto com o código e compartilhá-las com a equipe. Para usar apenas em uma conversa, vá direto às instruções para [Claude Projects](tutorials/TUTORIAL_CLAUDE.md) ou [ChatGPT](tutorials/TUTORIAL_CHATGPT.md).

| Ambiente | Instruções | Pasta que recebe as duas skills |
| --- | --- | --- |
| Claude Code pessoal | `~/.claude/CLAUDE.md` | `~/.claude/skills/` |
| Claude Code no projeto | `CLAUDE.md` na raiz | `.claude/skills/` |
| Codex pessoal | `~/.codex/AGENTS.md` | `~/.agents/skills/` |
| Codex no projeto | `AGENTS.md` na raiz | `.agents/skills/` |

O [guia do Codex](tutorials/TUTORIAL_CHATGPT.md) explica também a compatibilidade com `~/.codex/skills/`. Escolha um único local por skill em cada cliente. Os caminhos pessoais acima pressupõem o perfil padrão. `~` representa a pasta do usuário que executa o agente.

## 1. Obtenha uma cópia revisável

Com GitHub CLI e Git instalados, abra o terminal fora do projeto de destino. Se já tiver um clone, entre nele, confira `git status` e a revisão atual em vez de clonar outra vez.

```sh
gh repo clone HorselessName/prompts-para-chatgpt
cd prompts-para-chatgpt
git log -1 --oneline
```

Com apenas Git, copie o endereço HTTPS no botão **Code** do repositório, execute `git clone` seguido desse endereço e entre na pasta. Se estiver avaliando um PR, selecione a branch dele antes de continuar. Confira a revisão e leia o [instalador](scripts/install.py), a constituição e as duas skills antes de aplicar instruções globais.

## 2. Simule e instale no seu perfil

Os atalhos usam Python 3.10 ou mais recente, somente com a biblioteca padrão. A execução é local e não instala pacotes. Sem Python, use os passos manuais nos guias de cada cliente.

### Windows · PowerShell

Execute na raiz do clone. Rode apenas o par correspondente ao cliente escolhido. A primeira linha de cada par mostra o destino sem gravar.

```powershell
# Claude Code
.\agents_skills\scripts\install-claude-global.ps1 -DryRun
.\agents_skills\scripts\install-claude-global.ps1

# Codex
py -3 -I .\agents_skills\scripts\install.py --agent codex --dry-run
py -3 -I .\agents_skills\scripts\install.py --agent codex
```

Se o ambiente restringir scripts PowerShell, respeite a política local. Quando a execução de Python for permitida, o comando equivalente para Claude é `py -3 -I .\agents_skills\scripts\install.py --agent claude`. Se o Python 3 estiver disponível como `python`, substitua `py -3` por `python`.

### Linux, macOS e WSL · Bash

```bash
# Claude Code
bash agents_skills/scripts/install-claude-global.sh --dry-run
bash agents_skills/scripts/install-claude-global.sh

# Codex
python3 -I agents_skills/scripts/install.py --agent codex --dry-run
python3 -I agents_skills/scripts/install.py --agent codex
```

## 3. Instale em um projeto específico

Para compartilhar instruções com um time, use `--project` no lugar da instalação pessoal. Escolha a raiz **existente** do repositório de destino. O exemplo usa Claude. Troque `claude` por `codex` para o outro cliente.

```powershell
$projeto = Join-Path $HOME 'meu-projeto'
py -3 -I .\agents_skills\scripts\install.py --agent claude --project "$projeto" --dry-run
py -3 -I .\agents_skills\scripts\install.py --agent claude --project "$projeto"
git -C "$projeto" status --short
```

```bash
projeto="$HOME/meu-projeto"
python3 -I agents_skills/scripts/install.py --agent claude --project "$projeto" --dry-run
python3 -I agents_skills/scripts/install.py --agent claude --project "$projeto"
git -C "$projeto" status --short
```

Revise os novos arquivos e o diff da constituição. Concilie regras locais e retire instruções duplicadas antes de propor o PR do projeto. O instalador não executa comandos Git.

## 4. Entenda o que vai mudar

- São quatro arquivos de skill, duas entradas `SKILL.md` e suas duas referências, mais um bloco delimitado na constituição do cliente. Nenhuma pasta inteira do clone é instalada.
- Se a constituição já existe, o instalador preserva os bytes originais, salva uma cópia em `~/.engineering-skills-backups/` e acrescenta o bloco. Mantenha os backups privados. O conteúdo precisa estar em UTF-8.
- Repetir a mesma instalação não duplica o bloco nem cria outro backup. Se encontrar uma versão diferente, marcadores incompletos, arquivos de skill não gerenciados ou links simbólicos nos caminhos verificados, o instalador interrompe para revisão. Evite edições simultâneas.
- Em caso de interrupção, confira os arquivos já criados. A instalação grava a constituição por último e pode retomar cópias parciais idênticas. A criação exclusiva usa hard links temporários no mesmo diretório. Se o sistema de arquivos não os aceitar, use a instalação manual.
- Se o template já foi copiado manualmente por inteiro, o instalador mantém esse texto sem criar outro bloco. Use o [guia do Claude](tutorials/TUTORIAL_CLAUDE.md) ou o [guia do Codex e ChatGPT](tutorials/TUTORIAL_CHATGPT.md) para conferir a descoberta e as diferenças entre terminal, Desktop e Web.

## 5. Confira o comportamento em uma pasta de teste

Abra uma sessão nova para cada teste. Use dados fictícios e uma cópia isolada do projeto.

| Pedido | O que observar |
| --- | --- |
| “Corrija a grafia deste título local.” | Tier 1. Ajuste limitado à grafia. |
| “Corrija a exibição de zero neste formatador local e teste.” | Tier 2. Plano curto, reuso existente, comportamento em caso de falha e teste do zero. |
| “Mude a autorização de publicação no componente compartilhado.” | Tier 3. Consumidores identificados, opções, verificação no servidor e pausa antes da edição. |
| “Apenas revise o diff da publicação.” | Achados e lacunas, sem edição. Verificação de acesso entre tenants e ausência de efeitos após recusa. |

As instruções orientam o modelo. Restrinja as permissões das ferramentas quando precisar de uma garantia operacional de somente leitura.

## 6. Atualize ou remova sem perder personalizações

1. Confira `git status`, use `git pull --ff-only` na branch desejada e revise o que mudou. A instalação padrão faz cópias. Atualizar o clone por si só não altera as cópias.
2. Simule de novo. Se houver diferenças, compare a versão instalada com a nova, salve as regras atuais fora do repositório e mescle as alterações que quiser manter. Para uma reinstalação limpa, mova só as duas pastas instaladas para um backup privado e retire o bloco gerenciado antes de rodar o instalador novamente.
3. Para remover, retire apenas as duas pastas e o trecho entre `<!-- BEGIN engineering-skills -->` e `<!-- END engineering-skills -->`, inclusive os marcadores. Preserve as alterações feitas depois da instalação. Restaure o backup inteiro apenas se isso não descartar edições posteriores.
4. Abra uma nova sessão e confira novamente as instruções ativas.

Para executar os testes do instalador na raiz do clone, use `python3 -I -m unittest discover -s agents_skills/tests` ou `py -3 -I -m unittest discover -s agents_skills/tests`.

[Voltar à visão geral](README.md)
