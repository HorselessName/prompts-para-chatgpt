# Claude Code, Desktop e Claude Projects

[Guia de instalação](../TUTORIAL_IMPLEMENTACAO.md) · [Visão geral](../README.md)

## Claude Code no terminal

A constituição em [CLAUDE.md](../templates/CLAUDE.md) orienta o fluxo de trabalho. Cada pasta de skill fornece instruções especializadas e uma referência. Quando a tarefa corresponde à descrição, o agente pode selecionar a skill. Para escolher explicitamente, use o nome com `/`.

1. Abra o terminal com o mesmo usuário que executa o Claude Code. Confira `claude --version` e, se necessário, o resultado de `claude doctor`.
2. Escolha **pessoal** para todos os seus projetos locais ou **projeto** para versionar as regras junto com a equipe. Se estiver usando `CLAUDE_CONFIG_DIR`, confira o caminho efetivo em vez de assumir o perfil padrão.
3. Na raiz deste clone, execute [o instalador PowerShell](../scripts/install-claude-global.ps1) com `-DryRun` ou [o instalador Bash](../scripts/install-claude-global.sh) com `--dry-run`. Confirme os caminhos. Repita sem o parâmetro de simulação. Para o escopo de projeto, use `--project` conforme o [passo a passo](../TUTORIAL_IMPLEMENTACAO.md).
4. Abra uma sessão nova no projeto de destino. Use `/memory` para localizar as instruções e `/skills` ou o menu de `/` para conferir os nomes disponíveis na versão instalada.

### Instalação manual sem Python

Execute na raiz do clone. Os comandos abaixo pressupõem um perfil padrão. Para o escopo do projeto, substitua o destino por `.claude` **dentro do projeto de destino** e use o `CLAUDE.md` na raiz desse projeto. Confira também se há um `.claude/CLAUDE.md` que já cumpra essa função.

No PowerShell, copie para um destino sem skills homônimas.

```powershell
$destino = Join-Path $HOME '.claude'
$pasta = Join-Path $destino 'skills'
$nomes = 'architect-preflight', 'artisan-craftsman'
foreach ($nome in $nomes) {
    if (Test-Path -LiteralPath (Join-Path $pasta $nome)) { throw "Revise a skill existente: $nome" }
}
New-Item -ItemType Directory -Force -Path $pasta | Out-Null
foreach ($nome in $nomes) {
    Copy-Item -LiteralPath ".\agents_skills\$nome" -Destination $pasta -Recurse -ErrorAction Stop
}
$arquivo = Join-Path $destino 'CLAUDE.md'
if (Test-Path -LiteralPath $arquivo) {
    Write-Output 'Preserve o CLAUDE.md existente e integre o template manualmente.'
} else {
    Copy-Item -LiteralPath '.\agents_skills\templates\CLAUDE.md' -Destination $arquivo
}
```

No Bash, o bloco roda em um subshell para que uma interrupção preserve seu terminal.

```bash
(
  set -eu
  destino="$HOME/.claude"
  mkdir -p "$destino/skills"
  for nome in architect-preflight artisan-craftsman; do
    alvo="$destino/skills/$nome"
    if [ -e "$alvo" ] || [ -L "$alvo" ]; then
      echo "Revise a skill existente: $nome"
      exit 1
    fi
    cp -R "agents_skills/$nome" "$alvo"
  done
  if [ -e "$destino/CLAUDE.md" ] || [ -L "$destino/CLAUDE.md" ]; then
    echo "Integre o template manualmente ao CLAUDE.md existente."
  else
    cp agents_skills/templates/CLAUDE.md "$destino/CLAUDE.md"
  fi
)
```

Se já existir uma constituição, faça uma cópia privada antes de editar. Compare com o template, mantenha as regras específicas do projeto e incorpore o fluxo de decisão uma única vez. Para um projeto, revise o diff antes de versionar.

**Opção com vínculo simbólico no Bash.** Em uma instalação manual nova, substitua o comando de cópia que começa com `cp -R` por `ln -s "$PWD/agents_skills/$nome" "$alvo"`. As duas pastas passam a apontar para esse clone. Atualizar ou trocar a branch também muda as instruções às quais o agente tem acesso. Use um clone controlado e confira as alterações antes de abrir outra sessão. Mantenha o arquivo pessoal de instruções separado. O instalador automático recusa destinos vinculados.

## Claude Code no Desktop e na IDE

Na aba **Code**, abra uma sessão **local** na mesma pasta e com o mesmo usuário do terminal. CLI e Desktop locais compartilham configurações e instruções de projeto. Veja as instruções na sessão ou no painel do ambiente, se disponível. Em uma extensão de IDE, confira onde o processo do agente está sendo executado.

O perfil nativo do Windows e o de uma distribuição WSL podem ter pastas pessoais diferentes. O mesmo vale para uma conexão remota, um contêiner ou uma sessão em nuvem. Nesses casos, verifique a descoberta no ambiente efetivo. Para compartilhar com um ambiente remoto, prefira a instalação por projeto quando ele suportar essas pastas. O chat comum e o Cowork têm configuração própria.

## Claude na Web e chat comum

1. Para preferências pessoais, abra as configurações de perfil e registre uma orientação breve, como *“Em tarefas de engenharia, avalie impacto e autorização antes de editar. Aguarde meu aceite para alterações compartilhadas ou sensíveis.”*
2. Para um espaço dedicado, crie um **Project** e abra **Set project instructions** ou o equivalente em português. Informe o fluxo de trabalho e as regras de aprovação do [template](../templates/CLAUDE.md).
3. Adicione ao conhecimento do projeto cópias dos dois arquivos `SKILL.md` com nomes distintos, como `architect-preflight.md` e `artisan-craftsman.md`. Inclua também `plan-template.md` e `craftsmanship-checklist.md`. Use apenas material adequado aos participantes do projeto.
4. Peça ao modelo para consultar o Arquiteto no planejamento e o Artesão na implementação ou revisão. Adicionar referências ao chat não instala comandos de terminal nem concede acesso ao repositório.

## Teste de aceitação

Em um projeto de teste que já tenha um componente compartilhado, experimente:

```text
/architect-preflight Planeje uma mudança de permissão no componente de publicação.
Mostre os consumidores, as decisões de acesso e os testes. Não edite arquivos.
```

Confira os consumidores contra o repositório. Espere uma proposta, opções e a pausa do Tier 3. Depois de escolher uma alternativa, faça uma revisão explícita:

```text
/artisan-craftsman Revise o diff sem editar. Verifique quem pode publicar,
como o servidor decide e se o acesso negado deixa o estado intacto.
```

Repita o pedido sem o comando para avaliar a seleção automática. Se a skill não aparecer, confira o usuário, o caminho, a presença de `SKILL.md` e a política de personalização da organização. Uma skill pessoal com o mesmo nome pode ocultar a do projeto.
