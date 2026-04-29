#!/usr/bin/env bash
set -e

BIN_DIR="$HOME/.local/bin"
LIB_DIR="$HOME/.local/lib/cliboard"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Instalando cliboard..."
echo ""

# Copia todos os arquivos do projeto para o diretório lib
mkdir -p "$LIB_DIR"
cp "$SCRIPT_DIR/cliboard.py" "$LIB_DIR/"
cp "$SCRIPT_DIR/scanner.py"  "$LIB_DIR/"
cp "$SCRIPT_DIR/utils.py"    "$LIB_DIR/"
cp "$SCRIPT_DIR/i18n.py"     "$LIB_DIR/"
cp -r "$SCRIPT_DIR/ui"       "$LIB_DIR/"
chmod +x "$LIB_DIR/cliboard.py"

# Cria symlink em ~/.local/bin apontando para o lib
mkdir -p "$BIN_DIR"
ln -sf "$LIB_DIR/cliboard.py" "$BIN_DIR/cliboard"
echo "cliboard instalado em $BIN_DIR/cliboard -> $LIB_DIR/cliboard.py"

# Cria arquivo de pins se não existir
PINS_DIR="$HOME/.config/cliboard"
PINS_FILE="$PINS_DIR/pins.txt"
mkdir -p "$PINS_DIR"
if [[ ! -f "$PINS_FILE" ]]; then
    cat > "$PINS_FILE" << 'EOF'
# cliboard — pins
#
# Liste aqui os comandos de /usr/bin (ou qualquer outro lugar)
# que você quer ver no cliboard.
# Um comando por linha. Linhas com # são ignoradas.
#
# Exemplos:
# git
# htop
# fastfetch
# neovim
EOF
    echo "Arquivo de pins criado em $PINS_FILE"
fi

# Avisa se o diretório não estiver no PATH
if ! echo "$PATH" | grep -q "$BIN_DIR"; then
    echo ""
    echo "Aviso: $BIN_DIR nao esta no PATH."
    echo "Adicione ao seu perfil de shell:"
    echo "  export PATH=\"\$HOME/.local/bin:\$PATH\""
fi

# --- Funções de integração por shell ---

already_installed() {
    grep -q "cliboard shell integration" "$1" 2>/dev/null
}

add_zsh() {
    local config="$HOME/.zshrc"
    already_installed "$config" && echo "Integracao Zsh ja instalada em $config" && return
    cat >> "$config" << 'EOF'

# cliboard shell integration
cb() {
    if [[ $# -gt 0 ]]; then
        cliboard "$@"
        return
    fi
    local cmd
    cmd=$(cliboard 2>/dev/null)
    [[ -n "$cmd" ]] && print -z "$cmd "
}
EOF
    echo "Integracao Zsh adicionada em $config"
    echo "  -> Digite 'cb' para abrir o seletor. O comando selecionado aparecera no prompt."
}

add_bash() {
    local config="$HOME/.bashrc"
    already_installed "$config" && echo "Integracao Bash ja instalada em $config" && return
    cat >> "$config" << 'EOF'

# cliboard shell integration
cb() {
    if [[ $# -gt 0 ]]; then
        cliboard "$@"
        return
    fi
    local cmd line
    cmd=$(cliboard 2>/dev/null)
    if [[ -n "$cmd" ]]; then
        # read -e usa readline: o comando aparece editavel antes de executar
        read -e -i "$cmd " -p "$ " line
        if [[ -n "$line" ]]; then
            history -s "$line"
            eval "$line"
        fi
    fi
}
EOF
    echo "Integracao Bash adicionada em $config"
    echo "  -> Digite 'cb'. O comando selecionado aparecera num prompt editavel."
    echo "     Edite os argumentos e pressione Enter para executar."
}

add_fish() {
    local func_dir="$HOME/.config/fish/functions"
    local config="$func_dir/cb.fish"
    mkdir -p "$func_dir"
    if already_installed "$config"; then
        echo "Integracao Fish ja instalada em $config"
        return
    fi
    cat > "$config" << 'EOF'
# cliboard shell integration
function cb
    if test (count $argv) -gt 0
        cliboard $argv
        return
    end
    set cmd (cliboard 2>/dev/null)
    if test -n "$cmd"
        commandline -i "$cmd "
    end
end
EOF
    echo "Integracao Fish adicionada em $config"
    echo "  -> Digite 'cb' para abrir o seletor. O comando selecionado aparecera no prompt."
}

add_generic() {
    echo ""
    echo "Shell '$1' nao reconhecido automaticamente."
    echo "Adicione manualmente ao seu perfil de shell (ex: ~/.profile):"
    echo ""
    cat << 'EOF'
# cliboard shell integration
cb() {
    local cmd line
    cmd=$(cliboard 2>/dev/null)
    if [ -n "$cmd" ]; then
        printf "$ "
        read -e -i "$cmd " line 2>/dev/null || { printf "%s" "$cmd"; read line; }
        [ -n "$line" ] && eval "$line"
    fi
}
EOF
}

# --- Detecta o shell atual ---

SHELL_NAME="$(basename "$SHELL")"
echo ""
echo "Shell detectado: $SHELL_NAME"
echo ""

case "$SHELL_NAME" in
    zsh)  add_zsh ;;
    bash) add_bash ;;
    fish) add_fish ;;
    *)    add_generic "$SHELL_NAME" ;;
esac

echo ""
echo "Pronto! Abra um novo terminal ou recarregue seu perfil para usar 'cb'."
