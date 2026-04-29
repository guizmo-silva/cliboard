import os

STRINGS: dict[str, dict[str, str]] = {
    "en": {
        "scanning":     "Scanning installed programs...",
        "loading":      "Loading...  {current} / {total}",
        "hint":         "  q/Esc: quit  |  ←↑↓→: navigate  |  /: search  |  Enter: use  |  h: --help  |  p: pins",
        "help": """\
cliboard — CLI App Browser for Linux

Displays an interactive grid of all terminal programs installed on the system,
allowing you to navigate, search, and select commands quickly.

Usage:
  cliboard        Open the interactive selector
  cliboard --help Show this message

Navigation:
  ←↑↓→   Move between apps
  /       Activate search by name
  Enter   Pre-fills the terminal with the selected command
  h       Pre-fills the terminal with the command + --help
  q/Esc   Quit

Pins:
  Commands from /usr/bin or elsewhere can be pinned in:
  ~/.config/cliboard/pins.txt  (one command per line)

Shell integration:
  Use the 'cb' function installed by install.sh so the selected
  command appears directly in the terminal prompt.
""",
    },
    "pt": {
        "scanning":     "Escaneando programas instalados...",
        "loading":      "Carregando...  {current} / {total}",
        "hint":         "  q/Esc: sair  |  ←↑↓→: navegar  |  /: buscar  |  Enter: usar  |  h: --help  |  p: pins",
        "help": """\
cliboard — CLI App Browser for Linux

Exibe uma grade interativa com todos os programas de terminal instalados
no sistema, permitindo navegar, buscar e selecionar comandos rapidamente.

Uso:
  cliboard        Abre o seletor interativo
  cliboard --help Exibe esta mensagem

Navegação:
  ←↑↓→   Mover entre os apps
  /       Ativar busca por nome
  Enter   Pré-preenche o terminal com o comando selecionado
  h       Pré-preenche o terminal com o comando + --help
  q/Esc   Sair

Pins:
  Comandos de /usr/bin ou outros locais podem ser fixados em:
  ~/.config/cliboard/pins.txt  (um comando por linha)

Integração com o shell:
  Use a função 'cb' instalada pelo install.sh para que o comando
  selecionado apareça diretamente no prompt do terminal.
""",
    },
    "es": {
        "scanning":     "Escaneando programas instalados...",
        "loading":      "Cargando...  {current} / {total}",
        "hint":         "  q/Esc: salir  |  ←↑↓→: navegar  |  /: buscar  |  Enter: usar  |  h: --help  |  p: pins",
        "help": """\
cliboard — CLI App Browser for Linux

Muestra una cuadrícula interactiva con todos los programas de terminal instalados
en el sistema, permitiendo navegar, buscar y seleccionar comandos rápidamente.

Uso:
  cliboard        Abre el selector interactivo
  cliboard --help Muestra este mensaje

Navegación:
  ←↑↓→   Mover entre apps
  /       Activar búsqueda por nombre
  Enter   Pre-rellena el terminal con el comando seleccionado
  h       Pre-rellena el terminal con el comando + --help
  q/Esc   Salir

Integración con el shell:
  Use la función 'cb' instalada por install.sh para que el comando
  seleccionado aparezca directamente en el prompt del terminal.
""",
    },
    "fr": {
        "scanning":     "Analyse des programmes installés...",
        "loading":      "Chargement...  {current} / {total}",
        "hint":         "  q/Esc: quitter  |  ←↑↓→: naviguer  |  /: chercher  |  Enter: utiliser  |  h: --help  |  p: pins",
        "help": """\
cliboard — CLI App Browser for Linux

Affiche une grille interactive de tous les programmes terminaux installés
sur le système, permettant de naviguer, rechercher et sélectionner des commandes.

Usage:
  cliboard        Ouvre le sélecteur interactif
  cliboard --help Affiche ce message

Navigation:
  ←↑↓→   Déplacer entre les apps
  /       Activer la recherche par nom
  Enter   Pré-remplit le terminal avec la commande sélectionnée
  h       Pré-remplit le terminal avec la commande + --help
  q/Esc   Quitter

Intégration shell:
  Utilisez la fonction 'cb' installée par install.sh pour que la commande
  sélectionnée apparaisse directement dans le prompt du terminal.
""",
    },
    "de": {
        "scanning":     "Installierte Programme werden gescannt...",
        "loading":      "Lade...  {current} / {total}",
        "hint":         "  q/Esc: beenden  |  ←↑↓→: navigieren  |  /: suchen  |  Enter: verwenden  |  h: --help  |  p: pins",
        "help": """\
cliboard — CLI App Browser for Linux

Zeigt ein interaktives Raster aller installierten Terminal-Programme,
ermöglicht Navigation, Suche und schnelle Auswahl von Befehlen.

Verwendung:
  cliboard        Öffnet den interaktiven Selektor
  cliboard --help Zeigt diese Meldung

Navigation:
  ←↑↓→   Zwischen Apps bewegen
  /       Suche nach Name aktivieren
  Enter   Füllt das Terminal mit dem gewählten Befehl vor
  h       Füllt das Terminal mit dem Befehl + --help vor
  q/Esc   Beenden

Shell-Integration:
  Verwenden Sie die 'cb'-Funktion aus install.sh, damit der gewählte
  Befehl direkt in der Terminal-Eingabezeile erscheint.
""",
    },
    "it": {
        "scanning":     "Scansione dei programmi installati...",
        "loading":      "Caricamento...  {current} / {total}",
        "hint":         "  q/Esc: esci  |  ←↑↓→: naviga  |  /: cerca  |  Enter: usa  |  h: --help  |  p: pins",
        "help": """\
cliboard — CLI App Browser for Linux

Mostra una griglia interattiva di tutti i programmi terminale installati
nel sistema, permettendo di navigare, cercare e selezionare comandi rapidamente.

Uso:
  cliboard        Apre il selettore interattivo
  cliboard --help Mostra questo messaggio

Navigazione:
  ←↑↓→   Muovere tra le app
  /       Attivare la ricerca per nome
  Enter   Pre-compila il terminale con il comando selezionato
  h       Pre-compila il terminale con il comando + --help
  q/Esc   Esci

Integrazione shell:
  Usare la funzione 'cb' installata da install.sh affinché il comando
  selezionato appaia direttamente nel prompt del terminale.
""",
    },
}

_lang: str | None = None


def detect_lang() -> str:
    global _lang
    if _lang is not None:
        return _lang
    for var in ("LANGUAGE", "LC_ALL", "LC_MESSAGES", "LANG"):
        val = os.environ.get(var, "")
        if val and val not in ("C", "POSIX"):
            code = val.split(".")[0].lower()   # "pt_br.utf-8" → "pt_br"
            if code in STRINGS:
                _lang = code
                return _lang
            base = code.split("_")[0]          # "pt_br" → "pt"
            if base in STRINGS:
                _lang = base
                return _lang
    _lang = "en"
    return _lang


def t(key: str, **kwargs) -> str:
    lang = detect_lang()
    strings = STRINGS.get(lang, STRINGS["en"])
    text = strings.get(key) or STRINGS["en"].get(key, key)
    return text.format(**kwargs) if kwargs else text
