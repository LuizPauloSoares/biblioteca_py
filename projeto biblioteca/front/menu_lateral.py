"""
Menu lateral (sidebar) da Biblioteca com tema marrom madeira.
Exporta criar_menu_lateral, navegar_para e marcar_ativo.
"""

from PyQt5.QtWidgets import QFrame, QVBoxLayout, QWidget, QLabel, QPushButton, QStackedWidget
from PyQt5.QtCore import Qt

from front.estilo import CORES, FONTE_TITULO

botoes_menu = []
_paginas = None

ITENS_MENU = [
    ("◉", "Clientes",     0),
    ("▤", "Funcionários", 1),
    ("☷", "Livros",       2),
    ("⌖", "Endereços",    3),
    ("☎", "Telefones",    4),
]


def marcar_ativo(indice: int, botoes: list = None) -> None:
    """Desmarca todos os botões do menu e marca apenas o do índice recebido."""
    lista = botoes if botoes is not None else botoes_menu
    for i, btn in enumerate(lista):
        btn.setChecked(i == indice)


def navegar_para(indice: int, paginas: QStackedWidget = None) -> None:
    """Muda a página exibida no QStackedWidget e atualiza o botão ativo do menu."""
    alvo = paginas if paginas is not None else _paginas
    if alvo is not None and 0 <= indice < alvo.count():
        alvo.setCurrentIndex(indice)
    marcar_ativo(indice)


def criar_menu_lateral(paginas: QStackedWidget = None) -> QFrame:
    """Constrói e devolve o QFrame do menu lateral em marrom madeira."""
    global botoes_menu, _paginas
    if paginas is not None:
        _paginas = paginas

    menu = QFrame()
    menu.setObjectName("menu_lateral")
    menu.setFixedWidth(220)
    menu.setStyleSheet(f"""
        QFrame#menu_lateral {{
            background-color: {CORES['madeira']};
            border-right: 1px solid {CORES['madeira_borda']};
        }}
    """)

    layout = QVBoxLayout(menu)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(0)

    # ── Cabeçalho / Marca da biblioteca ───────────────
    header = QWidget()
    header.setFixedHeight(86)
    header.setStyleSheet("background-color: transparent;")

    h_layout = QVBoxLayout(header)
    h_layout.setContentsMargins(20, 18, 20, 14)
    h_layout.setSpacing(2)

    lbl_logo = QLabel("Biblioteca")
    lbl_logo.setObjectName("logo_biblioteca")
    lbl_logo.setStyleSheet(
        f"color: {CORES['texto_claro']}; font-family: {FONTE_TITULO}; "
        f"font-size: 20px; font-weight: bold;"
    )

    lbl_subtitulo = QLabel("acervo e cadastro")
    lbl_subtitulo.setStyleSheet(
        f"color: {CORES['dourado_suave']}; font-family: {FONTE_TITULO}; "
        f"font-size: 11px; font-style: italic;"
    )

    h_layout.addWidget(lbl_logo)
    h_layout.addWidget(lbl_subtitulo)
    layout.addWidget(header)

    sep = QFrame()
    sep.setFrameShape(QFrame.HLine)
    sep.setStyleSheet(f"background-color: {CORES['madeira_hover']}; max-height: 1px; border: none;")
    layout.addWidget(sep)
    layout.addSpacing(14)

    lbl_nav = QLabel("  NAVEGAÇÃO")
    lbl_nav.setStyleSheet(
        f"color: {CORES['dourado_suave']}; font-size: 10px; "
        f"font-weight: bold; letter-spacing: 2px; padding: 0px 14px 6px 14px;"
    )
    layout.addWidget(lbl_nav)

    # ── Itens de navegação ────────────────────────────
    botoes_menu = []

    for icone, rotulo, indice in ITENS_MENU:
        btn = QPushButton(f"  {icone}   {rotulo}")
        btn.setObjectName("btn_menu")
        btn.setCheckable(True)
        btn.setFixedHeight(46)
        btn.setCursor(Qt.PointingHandCursor)
        btn.clicked.connect(lambda checked, i=indice: navegar_para(i))

        botoes_menu.append(btn)
        layout.addWidget(btn)

    if botoes_menu:
        botoes_menu[0].setChecked(True)

    layout.addStretch()

    sep_rodape = QFrame()
    sep_rodape.setFrameShape(QFrame.HLine)
    sep_rodape.setStyleSheet(f"background-color: {CORES['madeira_hover']}; max-height: 1px; border: none;")
    layout.addWidget(sep_rodape)

    rodape = QLabel("SENAC-SP · Projeto Escola")
    rodape.setStyleSheet(
        f"color: {CORES['dourado_suave']}; font-family: {FONTE_TITULO}; "
        f"font-size: 10px; font-style: italic; padding: 14px;"
    )
    rodape.setAlignment(Qt.AlignCenter)
    layout.addWidget(rodape)

    return menu
