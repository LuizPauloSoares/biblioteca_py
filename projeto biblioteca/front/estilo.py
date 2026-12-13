"""
Paleta de cores e folha de estilos global (QSS) da interface da Biblioteca.
Centraliza o tema visual para facilitar ajustes futuros em um único arquivo.
"""

CORES = {
    "fundo":            "#F6EFE0",   # creme / papel envelhecido (fundo principal)
    "painel":           "#FFFBF1",   # papel claro (tabelas, cards e campos)
    "borda":            "#CFC0A3",   # bege envelhecido (bordas e divisórias)
    "madeira":          "#4A3224",   # marrom madeira (menu lateral)
    "madeira_hover":    "#5D4030",   # madeira clara ao passar o mouse / ativo
    "madeira_borda":    "#3A261B",   # contorno sutil do menu madeira
    "dourado":          "#C9A25A",   # dourado (destaque, borda ativa e detalhes)
    "dourado_suave":    "#E2C792",   # dourado claro para subtítulos sobre madeira
    "texto":            "#3B2A1E",   # marrom escuro (texto principal)
    "texto_suave":      "#7A6352",   # marrom suave (subtítulos e rótulos)
    "texto_claro":      "#F6EFE0",   # creme claro (texto sobre madeira)
    "botao":            "#6B4A33",   # marrom couro (botões principais)
    "botao_hover":      "#7F593E",   # marrom couro ao passar o mouse
    "cabecalho_tabela": "#EFE4CE",   # cabeçalho da tabela em tom pergaminho
    "linha_alternada":  "#FAF4E6",   # tom suave para linhas alternadas
    "linha_grade":      "#EAE0CC",   # divisória suave entre linhas da tabela
    "sucesso_bg":       "#DFEAD6",
    "sucesso_texto":    "#3E6332",
    "sucesso_borda":    "#B8CFA8",
    "alerta_bg":        "#F6E7C8",
    "alerta_texto":     "#7C5619",
    "alerta_borda":     "#DFC28C",
    "erro_bg":          "#F3D6D3",
    "erro_texto":       "#8A352E",
    "erro_borda":       "#DEB0AB",
}

FONTE_TITULO = "'Georgia', 'Times New Roman', serif"
FONTE_TEXTO = "'Segoe UI', 'Ubuntu', sans-serif"

ESTILO_GLOBAL = f"""
    QMainWindow, QWidget {{
        background-color: {CORES['fundo']};
        color: {CORES['texto']};
        font-family: {FONTE_TEXTO};
    }}

    QLabel {{
        background-color: transparent;
    }}

    QLabel#titulo_secao, QLabel#logo_biblioteca {{
        font-family: {FONTE_TITULO};
    }}

    QFrame#menu_lateral {{
        background-color: {CORES['madeira']};
        border-right: 1px solid {CORES['madeira_borda']};
    }}

    QPushButton#btn_menu {{
        background-color: transparent;
        color: {CORES['texto_claro']};
        border: none;
        border-left: 4px solid transparent;
        padding: 12px 20px;
        text-align: left;
        font-size: 14px;
        border-radius: 0px;
    }}
    QPushButton#btn_menu:hover {{
        background-color: {CORES['madeira_hover']};
        color: #FFFFFF;
        border-left: 4px solid {CORES['dourado']};
    }}
    QPushButton#btn_menu:checked {{
        background-color: {CORES['madeira_hover']};
        color: {CORES['dourado']};
        border-left: 4px solid {CORES['dourado']};
        font-weight: bold;
    }}

    QPushButton#btn_acao {{
        background-color: {CORES['botao']};
        color: {CORES['painel']};
        border: none;
        border-radius: 6px;
        padding: 9px 18px;
        font-size: 13px;
        font-weight: bold;
    }}
    QPushButton#btn_acao:hover {{
        background-color: {CORES['botao_hover']};
    }}
    QPushButton#btn_acao:pressed {{
        background-color: {CORES['madeira']};
    }}

    QPushButton#btn_secundario {{
        background-color: {CORES['painel']};
        color: {CORES['texto']};
        border: 1px solid {CORES['borda']};
        border-radius: 6px;
        padding: 8px 14px;
        font-size: 13px;
    }}
    QPushButton#btn_secundario:hover {{
        background-color: {CORES['cabecalho_tabela']};
        border-color: {CORES['dourado']};
    }}

    QFrame#card_busca, QFrame#card_tabela, QFrame#card_form {{
        background-color: {CORES['painel']};
        border: 1px solid {CORES['borda']};
        border-radius: 10px;
    }}

    QPushButton#btn_aba {{
        background-color: {CORES['painel']};
        color: {CORES['texto_suave']};
        border: 1px solid {CORES['borda']};
        border-radius: 7px;
        padding: 8px 16px;
        font-size: 13px;
        font-weight: bold;
    }}
    QPushButton#btn_aba:hover {{
        background-color: {CORES['cabecalho_tabela']};
        color: {CORES['texto']};
        border-color: {CORES['dourado']};
    }}
    QPushButton#btn_aba:checked {{
        background-color: {CORES['madeira']};
        color: {CORES['texto_claro']};
        border: 1px solid {CORES['madeira']};
        border-bottom: 3px solid {CORES['dourado']};
    }}

    QLineEdit#campo_busca {{
        background-color: #FFFFFF;
        color: {CORES['texto']};
        border: 1px solid {CORES['borda']};
        border-radius: 6px;
        padding: 8px 12px;
        font-size: 13px;
    }}
    QLineEdit#campo_busca:focus {{
        border: 1px solid {CORES['dourado']};
    }}

    QComboBox#combo_filtro, QComboBox#combo_form {{
        background-color: #FFFFFF;
        color: {CORES['texto']};
        border: 1px solid {CORES['borda']};
        border-radius: 6px;
        padding: 6px 12px;
        font-size: 13px;
    }}
    QComboBox#combo_filtro:hover, QComboBox#combo_filtro:focus,
    QComboBox#combo_form:hover, QComboBox#combo_form:focus {{
        border: 1px solid {CORES['dourado']};
    }}
    QComboBox#combo_filtro QAbstractItemView,
    QComboBox#combo_form QAbstractItemView {{
        background-color: {CORES['painel']};
        color: {CORES['texto']};
        border: 1px solid {CORES['borda']};
        selection-background-color: {CORES['cabecalho_tabela']};
        selection-color: {CORES['texto']};
        outline: 0;
    }}

    QTableWidget#tabela_dados {{
        background-color: {CORES['painel']};
        alternate-background-color: {CORES['linha_alternada']};
        color: {CORES['texto']};
        border: none;
        gridline-color: {CORES['linha_grade']};
        selection-background-color: {CORES['cabecalho_tabela']};
        selection-color: {CORES['texto']};
        font-size: 13px;
        outline: 0;
    }}
    QTableWidget#tabela_dados::item {{
        padding: 6px 10px;
        border-bottom: 1px solid {CORES['linha_grade']};
    }}
    QHeaderView::section {{
        background-color: {CORES['cabecalho_tabela']};
        color: {CORES['texto_suave']};
        border: none;
        border-bottom: 1px solid {CORES['borda']};
        padding: 11px 10px;
        font-size: 12px;
        font-weight: bold;
    }}

    QFrame#separador {{
        background-color: {CORES['borda']};
        max-height: 1px;
    }}
    QFrame#separador_dourado {{
        background-color: {CORES['dourado']};
        max-height: 1px;
    }}

    QScrollArea {{
        background-color: transparent;
        border: none;
    }}
    QScrollBar:vertical {{
        background: {CORES['painel']};
        width: 8px;
        border-radius: 4px;
    }}
    QScrollBar::handle:vertical {{
        background: {CORES['borda']};
        border-radius: 4px;
    }}
    QScrollBar::handle:vertical:hover {{
        background: {CORES['dourado']};
    }}
"""
