# cliboard — CLI App Browser for Linux

## O que é esse projeto

`cliboard` é uma ferramenta de terminal (TUI) que lista visualmente os programas de linha de comando instalados no sistema Linux do usuário, apresentando-os como botões navegáveis desenhados com caracteres. O objetivo é resolver um problema simples: o usuário instala várias CLIs ao longo do tempo e acaba esquecendo quais tem disponíveis.

O usuário executa um único comando (`cliboard`) e vê uma grade interativa com todos os programas de terminal instalados, podendo navegar, buscar e obter informações sobre cada um.

---

## Stack

- **Linguagem:** Python 3 (sem dependências externas — usar apenas stdlib)
- **Interface:** `curses` (nativo do Linux/macOS)
- **Alvo:** Linux (Fedora 43 principalmente, mas compatível com distros comuns)

---

## Funcionalidades planejadas (v0.1)

### Interface principal
- Grade de botões navegáveis desenhados com box-drawing characters (`╭─╮ │ │ ╰─╯`)
- Cada botão exibe o nome do programa
- Navegação com setas do teclado
- Barra de busca para filtrar os botões em tempo real (ativada com `/` ou digitando direto)
- Painel lateral ou linha de status mostrando descrição breve do programa selecionado (via `man -f` ou `--help`)

### Coleta e filtragem de binários
Buscar executáveis nos diretórios:
- `~/.local/bin`
- `/usr/local/bin`
- `/usr/bin`

Filtrar para mostrar **apenas CLIs reais**, excluindo:
- Scripts internos do sistema (prefixos como `x86_64-`, `dh_`, `py3`, etc.)
- Bibliotecas e helpers sem uso direto pelo usuário
- Binários sem página `man` nem resposta a `--help` ou `-h`

Heurísticas de filtragem sugeridas:
1. Verificar se existe entrada no `man` (`man -f <cmd>`)
2. Verificar se o binário aceita `--help` sem travar
3. Checar uma lista de prefixos/sufixos conhecidos de helpers do sistema para excluir

### Ação ao selecionar
- `Enter` → exibe o output de `<cmd> --help` ou `man <cmd>` em uma tela de detalhe
- `q` ou `Esc` → volta para a grade principal

---

## Estrutura de arquivos sugerida

```
cliboard/
├── CLAUDE.md          ← este arquivo
├── README.md
├── cliboard.py        ← entry point principal
├── scanner.py         ← lógica de coleta e filtragem de binários
├── ui/
│   ├── grid.py        ← renderização da grade de botões
│   ├── search.py      ← lógica da barra de busca
│   └── detail.py      ← tela de detalhe do app selecionado
└── utils.py           ← helpers gerais
```

---

## Como rodar (após implementado)

```bash
python cliboard.py
```

Ou, se instalado no PATH:

```bash
cliboard
```

---

## Notas de desenvolvimento

- Priorizar **performance na coleta**: o scan dos binários deve ser feito uma vez e cacheado durante a sessão
- A filtragem deve ser **não-bloqueante**: nunca executar um binário desconhecido para testar — usar apenas `man -f`, leitura de metadados do arquivo, e listas de exclusão
- O layout da grade deve se **adaptar ao tamanho do terminal** automaticamente
- Manter o código modular para facilitar iterações — a UI e o scanner devem ser independentes

---

## Contexto do desenvolvedor

- Designer gráfico com conhecimento básico/intermediário em programação
- Usa Linux Fedora 43 em dual-boot com Windows
- Prefere soluções incrementais: implementar uma coisa por vez e testar antes de avançar
- Usa Claude Code via terminal (VSCodium + Zsh + Oh My Zsh)
