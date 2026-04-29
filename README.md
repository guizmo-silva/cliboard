# cliboard

🇺🇸 [English](#cliboard-)

🇧🇷 Navegador visual de CLIs para Linux. Exibe todos os programas de terminal instalados no seu sistema em uma grade interativa, para que você nunca mais esqueça quais ferramentas tem disponíveis.

```
               C L I B O A R D

╭──────╮ ╭──────╮ ╭──────╮ ╭──────╮ ╭──────╮
│  git │ │  gh  │ │ curl │ │ rg   │ │ fzf  │
╰──────╯ ╰──────╯ ╰──────╯ ╰──────╯ ╰──────╯
╭──────╮ ╭──────╮ ╭──────╮ ╭──────╮ ╭──────╮
│ bat  │ │ fd   │ │ jq   │ │ htop │ │ tmux │
╰──────╯ ╰──────╯ ╰──────╯ ╰──────╯ ╰──────╯

  git: the stupid content tracker
  q/Esc: sair  |  ←↑↓→: navegar  |  /: buscar  |  Enter: usar  |  h: --help  |  p: pins
```

## Funcionalidades

- Grade de botões navegável que se adapta ao tamanho do terminal
- Busca em tempo real pelo nome do app (tecle `/` ou comece a digitar)
- Descrições automáticas via `man` ou gerenciador de pacotes (`rpm`, `dpkg`, `pacman`)
- **Enter** — pré-preenche o terminal com o comando selecionado
- **h** — pré-preenche o terminal com o comando + `--help`
- **p** — abre o arquivo de pins no editor para adicionar comandos de `/usr/bin`
- Tradução automática para o idioma do sistema (pt, en, es, fr, de, it)

## Requisitos

- Python 3.10+
- Linux (testado no Fedora 43)
- Nenhuma dependência externa — apenas biblioteca padrão do Python

## Instalação

Clone o repositório e rode o script de instalação:

```bash
git clone git@github.com:guizmo-silva/cliboard.git
cd cliboard
bash install.sh
```

O script instala os arquivos em `~/.local/lib/cliboard/`, cria um link em `~/.local/bin/cliboard` e adiciona a função `cb` ao perfil do seu shell (Zsh, Bash ou Fish).

Abra um novo terminal e use:

```bash
cb
```

> Se `~/.local/bin` não estiver no seu PATH, adicione ao perfil do shell:
> ```bash
> export PATH="$HOME/.local/bin:$PATH"
> ```

## Uso

| Tecla | Ação |
|---|---|
| `←↑↓→` | Navegar entre os apps |
| `/` | Ativar busca por nome |
| `Enter` | Pré-preenche o terminal com o comando |
| `h` | Pré-preenche o terminal com o comando + `--help` |
| `p` | Abre o arquivo de pins no editor |
| `q` ou `Esc` | Sair |

```bash
cliboard --help   # exibe ajuda
```

## Pins

Por padrão o cliboard exibe apenas ferramentas dos diretórios do usuário (`~/.local/bin`, `~/.cargo/bin`, etc.). Para incluir comandos instalados pelo gerenciador de pacotes em `/usr/bin`, adicione-os ao arquivo de pins:

```
~/.config/cliboard/pins.txt
```

Pressione `p` dentro do app para abrir o arquivo no editor diretamente. Após salvar e fechar, a grade é recarregada automaticamente.

O editor usado é detectado automaticamente na ordem: `nano` → `vim` → `neovim` → `vi`.

Exemplo de `pins.txt`:

```
# Comandos que quero ver no cliboard
fastfetch
git
htop
neovim
docker
```

## Como funciona a integração com o shell

Ao pressionar Enter, o cliboard encerra e o comando selecionado aparece no prompt do terminal — pronto para você adicionar argumentos ou executar diretamente.

No **Zsh** e **Fish**, o comando aparece no prompt principal (usando `print -z` e `commandline -i`). No **Bash**, um sub-prompt editável com readline é exibido.

## Idiomas suportados

A interface detecta automaticamente o idioma do sistema via `LANG`/`LC_ALL`:

| Código | Idioma |
|---|---|
| `pt` | Português |
| `en` | Inglês |
| `es` | Espanhol |
| `fr` | Francês |
| `de` | Alemão |
| `it` | Italiano |

## Estrutura do projeto

```
cliboard/
├── cliboard.py   — entry point e interface principal
├── scanner.py    — coleta e filtragem de binários
├── utils.py      — descrições via man e gerenciador de pacotes
├── i18n.py       — traduções e detecção de idioma
├── install.sh    — script de instalação
└── ui/
    ├── grid.py   — grade de botões
    ├── search.py — barra de busca
    └── detail.py — tela de detalhe (--help)
```

---

# cliboard 🇺🇸

A visual CLI browser for Linux. Displays all terminal programs installed on your system in an interactive grid, so you never forget which tools you have available.

```
               C L I B O A R D

╭──────╮ ╭──────╮ ╭──────╮ ╭──────╮ ╭──────╮
│  git │ │  gh  │ │ curl │ │ rg   │ │ fzf  │
╰──────╯ ╰──────╯ ╰──────╯ ╰──────╯ ╰──────╯
╭──────╮ ╭──────╮ ╭──────╮ ╭──────╮ ╭──────╮
│ bat  │ │ fd   │ │ jq   │ │ htop │ │ tmux │
╰──────╯ ╰──────╯ ╰──────╯ ╰──────╯ ╰──────╯

  git: the stupid content tracker
  q/Esc: quit  |  ←↑↓→: navigate  |  /: search  |  Enter: use  |  h: --help  |  p: pins
```

## Features

- Navigable button grid that adapts to the terminal size
- Real-time search by app name (press `/` or just start typing)
- Automatic descriptions via `man` or package manager (`rpm`, `dpkg`, `pacman`)
- **Enter** — pre-fills the terminal with the selected command
- **h** — pre-fills the terminal with the command + `--help`
- **p** — opens the pins file in an editor to add commands from `/usr/bin`
- Automatic translation based on system language (pt, en, es, fr, de, it)

## Requirements

- Python 3.10+
- Linux (tested on Fedora 43)
- No external dependencies — standard library only

## Installation

Clone the repository and run the install script:

```bash
git clone git@github.com:guizmo-silva/cliboard.git
cd cliboard
bash install.sh
```

The script installs the files to `~/.local/lib/cliboard/`, creates a symlink at `~/.local/bin/cliboard`, and adds the `cb` function to your shell profile (Zsh, Bash or Fish).

Open a new terminal and use:

```bash
cb
```

> If `~/.local/bin` is not in your PATH, add it to your shell profile:
> ```bash
> export PATH="$HOME/.local/bin:$PATH"
> ```

## Usage

| Key | Action |
|---|---|
| `←↑↓→` | Navigate between apps |
| `/` | Activate search by name |
| `Enter` | Pre-fills the terminal with the command |
| `h` | Pre-fills the terminal with the command + `--help` |
| `p` | Opens the pins file in an editor |
| `q` or `Esc` | Quit |

```bash
cliboard --help   # show help
```

## Pins

By default, cliboard only shows tools from user directories (`~/.local/bin`, `~/.cargo/bin`, etc.). To include commands installed by the package manager in `/usr/bin`, add them to the pins file:

```
~/.config/cliboard/pins.txt
```

Press `p` inside the app to open the file in an editor directly. After saving and closing, the grid reloads automatically.

The editor is detected in order: `nano` → `vim` → `neovim` → `vi`.

Example `pins.txt`:

```
# Commands I want to see in cliboard
fastfetch
git
htop
neovim
docker
```

## Shell integration

When you press Enter, cliboard exits and the selected command appears in the terminal prompt — ready for you to add arguments or run directly.

On **Zsh** and **Fish**, the command appears in the main prompt (using `print -z` and `commandline -i`). On **Bash**, an editable readline sub-prompt is shown.

## Supported languages

The interface automatically detects the system language via `LANG`/`LC_ALL`:

| Code | Language |
|---|---|
| `pt` | Portuguese |
| `en` | English |
| `es` | Spanish |
| `fr` | French |
| `de` | German |
| `it` | Italian |

## Project structure

```
cliboard/
├── cliboard.py   — entry point and main interface
├── scanner.py    — binary collection and filtering
├── utils.py      — descriptions via man and package manager
├── i18n.py       — translations and language detection
├── install.sh    — installation script
└── ui/
    ├── grid.py   — button grid
    ├── search.py — search bar
    └── detail.py — detail view (--help)
```

---

##### Found this useful? Buy me a coffee 😉

<a href='https://ko-fi.com/M4M41W6IPV' target='_blank'><img height='36' style='border:0px;height:36px;' src='https://storage.ko-fi.com/cdn/kofi1.png?v=6' border='0' alt='Buy Me a Coffee at ko-fi.com' /></a>
