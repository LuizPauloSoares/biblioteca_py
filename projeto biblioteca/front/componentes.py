"""
Componentes reutilizáveis para montar as telas do front-end no tema da Biblioteca.
Inclui abas segmentadas (Consultar, Cadastrar, Operações), busca com validação Regex,
formulários com feedback visual em tempo real e tabela estilizada.
"""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel,
    QLineEdit, QPushButton, QComboBox, QTableWidget, QTableWidgetItem,
    QHeaderView, QFrame, QAbstractItemView, QStackedWidget, QScrollArea,
    QMessageBox
)
from PyQt5.QtCore import Qt, QRegularExpression
from PyQt5.QtGui import QRegularExpressionValidator

from front.estilo import CORES, FONTE_TITULO
from front.validacao import (
    LIMITES_CAMPO,
    MAPA_FILTRO_REGEX,
    REGRAS_REGEX,
    VALIDADORES_DIGITACAO,
    validar_valor_regex,
)

VARIANTES_STATUS = {
    "ativo":       ("sucesso_bg", "sucesso_texto", "sucesso_borda"),
    "disponível":  ("sucesso_bg", "sucesso_texto", "sucesso_borda"),
    "emprestado":  ("alerta_bg",  "alerta_texto",  "alerta_borda"),
    "pendente":    ("alerta_bg",  "alerta_texto",  "alerta_borda"),
    "bloqueado":   ("erro_bg",    "erro_texto",    "erro_borda"),
    "inativo":     ("erro_bg",    "erro_texto",    "erro_borda"),
    "esgotado":    ("erro_bg",    "erro_texto",    "erro_borda"),
}


def _estilo_input(estado: str = "neutro") -> str:
    """Retorna QSS de QLineEdit conforme estado visual: neutro, valido ou invalido."""
    borda = CORES["borda"]
    fundo = "#FFFFFF"
    if estado == "valido":
        borda = CORES["sucesso_texto"]
        fundo = "#F7FBF4"
    elif estado == "invalido":
        borda = CORES["erro_texto"]
        fundo = "#FDF6F5"

    return (
        f"QLineEdit {{ background-color: {fundo}; color: {CORES['texto']}; "
        f"border: 1.5px solid {borda}; border-radius: 6px; "
        f"padding: 5px 10px; font-size: 13px; }} "
        f"QLineEdit:focus {{ border: 1.5px solid {CORES['dourado']}; }}"
    )


def _dica_limpa(regra: str) -> str:
    """Extrai a orientação amigável da mensagem de erro da regra Regex."""
    if regra not in REGRAS_REGEX:
        return "Preenchimento livre."
    msg = REGRAS_REGEX[regra][1]
    if "inválido: " in msg:
        dica = msg.split("inválido: ", 1)[1]
    elif "inválida: " in msg:
        dica = msg.split("inválida: ", 1)[1]
    else:
        dica = msg
    return dica[0].upper() + dica[1:]


def criar_cabecalho(
    titulo: str,
    subtitulo: str,
    rotulo_secao: str = "SEÇÃO",
) -> tuple:
    """Cria o cabeçalho com título em Georgia à esquerda e badge contador à direita."""
    linha_cabecalho = QHBoxLayout()
    linha_cabecalho.setContentsMargins(0, 0, 0, 0)

    coluna_texto = QVBoxLayout()
    coluna_texto.setSpacing(3)

    lbl_rotulo = QLabel(rotulo_secao.upper())
    lbl_rotulo.setStyleSheet(
        f"color: {CORES['botao']}; font-size: 11px; "
        f"font-weight: bold; letter-spacing: 2px;"
    )

    lbl_titulo = QLabel(titulo)
    lbl_titulo.setObjectName("titulo_secao")
    lbl_titulo.setStyleSheet(
        f"color: {CORES['texto']}; font-family: {FONTE_TITULO}; "
        f"font-size: 28px; font-weight: bold;"
    )

    lbl_sub = QLabel(subtitulo)
    lbl_sub.setStyleSheet(
        f"color: {CORES['texto_suave']}; font-family: {FONTE_TITULO}; "
        f"font-size: 13px; font-style: italic;"
    )

    coluna_texto.addWidget(lbl_rotulo)
    coluna_texto.addWidget(lbl_titulo)
    coluna_texto.addWidget(lbl_sub)

    lbl_contador = QLabel("0 registros")
    lbl_contador.setObjectName("badge_contador")
    lbl_contador.setAlignment(Qt.AlignCenter)
    lbl_contador.setStyleSheet(
        f"background-color: {CORES['cabecalho_tabela']}; "
        f"color: {CORES['botao']}; "
        f"border: 1px solid {CORES['borda']}; "
        f"border-radius: 14px; "
        f"padding: 6px 14px; "
        f"font-size: 12px; "
        f"font-weight: bold;"
    )

    linha_cabecalho.addLayout(coluna_texto, 1)
    linha_cabecalho.addWidget(lbl_contador, 0, Qt.AlignBottom)
    return linha_cabecalho, lbl_contador


def criar_divisor_duplo() -> QVBoxLayout:
    """Cria uma linha divisória dupla clássica em bege e dourado."""
    box = QVBoxLayout()
    box.setSpacing(3)

    linha_superior = QFrame()
    linha_superior.setObjectName("separador")
    linha_superior.setFrameShape(QFrame.HLine)

    linha_inferior = QFrame()
    linha_inferior.setObjectName("separador_dourado")
    linha_inferior.setFrameShape(QFrame.HLine)

    box.addWidget(linha_superior)
    box.addWidget(linha_inferior)
    return box


def criar_linha_busca(
    placeholder: str,
    texto_novo: str = "+ Novo",
    filtros: list = None,
) -> tuple:
    """Cria o card da barra de busca com filtro, campo com Regex e ações."""
    card = QFrame()
    card.setObjectName("card_busca")

    layout_card = QVBoxLayout(card)
    layout_card.setContentsMargins(14, 12, 14, 10)
    layout_card.setSpacing(6)

    linha = QHBoxLayout()
    linha.setSpacing(10)

    combo_filtro = None
    if filtros:
        lbl_filtrar = QLabel("Filtrar por:")
        lbl_filtrar.setStyleSheet(
            f"color: {CORES['texto_suave']}; font-size: 12px; font-weight: bold; border: none;"
        )
        linha.addWidget(lbl_filtrar)

        combo_filtro = QComboBox()
        combo_filtro.setObjectName("combo_filtro")
        combo_filtro.addItems(filtros)
        combo_filtro.setFixedHeight(38)
        combo_filtro.setMinimumWidth(130)
        combo_filtro.setCursor(Qt.PointingHandCursor)
        linha.addWidget(combo_filtro)

    campo_busca = QLineEdit()
    campo_busca.setObjectName("campo_busca")
    campo_busca.setPlaceholderText(placeholder)
    campo_busca.setClearButtonEnabled(True)
    campo_busca.setFixedHeight(38)
    campo_busca.setStyleSheet(_estilo_input("neutro"))

    btn_buscar = QPushButton("Buscar")
    btn_buscar.setObjectName("btn_secundario")
    btn_buscar.setFixedHeight(38)
    btn_buscar.setCursor(Qt.PointingHandCursor)

    btn_limpar = QPushButton("Limpar")
    btn_limpar.setObjectName("btn_secundario")
    btn_limpar.setFixedHeight(38)
    btn_limpar.setCursor(Qt.PointingHandCursor)

    btn_novo = QPushButton(texto_novo)
    btn_novo.setObjectName("btn_acao")
    btn_novo.setFixedHeight(38)
    btn_novo.setCursor(Qt.PointingHandCursor)

    linha.addWidget(campo_busca, 1)
    linha.addWidget(btn_buscar)
    linha.addWidget(btn_limpar)
    linha.addWidget(btn_novo)

    lbl_regex_busca = QLabel("Filtro livre.")
    lbl_regex_busca.setObjectName("lbl_regex_busca")
    lbl_regex_busca.setStyleSheet(
        f"color: {CORES['texto_suave']}; font-size: 11px; border: none; padding-left: 2px;"
    )

    layout_card.addLayout(linha)
    layout_card.addWidget(lbl_regex_busca)

    return card, combo_filtro, campo_busca, btn_buscar, btn_limpar, btn_novo, lbl_regex_busca


def criar_badge_status(texto: str) -> QWidget:
    """Cria uma pílula de status centralizada para exibição dentro da tabela."""
    chave = texto.strip().lower()
    bg_key, txt_key, brd_key = VARIANTES_STATUS.get(
        chave, ("alerta_bg", "alerta_texto", "alerta_borda")
    )

    container = QWidget()
    container.setStyleSheet("background: transparent;")
    layout = QHBoxLayout(container)
    layout.setContentsMargins(6, 4, 6, 4)
    layout.setAlignment(Qt.AlignCenter)

    badge = QLabel(texto)
    badge.setAlignment(Qt.AlignCenter)
    badge.setStyleSheet(
        f"background-color: {CORES[bg_key]}; "
        f"color: {CORES[txt_key]}; "
        f"border: 1px solid {CORES[brd_key]}; "
        f"border-radius: 10px; "
        f"padding: 2px 10px; "
        f"font-size: 11px; "
        f"font-weight: bold;"
    )
    layout.addWidget(badge)
    return container


def criar_acoes_linha(ao_editar=None, ao_excluir=None) -> QWidget:
    """Cria os botões visuais de Editar e Excluir para a coluna de ações."""
    container = QWidget()
    container.setStyleSheet("background: transparent;")
    layout = QHBoxLayout(container)
    layout.setContentsMargins(4, 2, 4, 2)
    layout.setSpacing(6)
    layout.setAlignment(Qt.AlignCenter)

    estilo_base = f"""
        QPushButton {{
            background-color: {CORES['fundo']};
            color: {CORES['texto']};
            border: 1px solid {CORES['borda']};
            border-radius: 6px;
            font-size: 13px;
            padding: 0px;
        }}
        QPushButton:hover {{
            background-color: {CORES['cabecalho_tabela']};
            border-color: {CORES['dourado']};
        }}
    """
    estilo_excluir = f"""
        QPushButton {{
            background-color: {CORES['fundo']};
            color: {CORES['erro_texto']};
            border: 1px solid {CORES['borda']};
            border-radius: 6px;
            font-size: 13px;
            padding: 0px;
        }}
        QPushButton:hover {{
            background-color: {CORES['erro_bg']};
            border-color: {CORES['erro_borda']};
        }}
    """

    btn_editar = QPushButton("✎")
    btn_editar.setToolTip("Editar registro")
    btn_editar.setFixedSize(28, 28)
    btn_editar.setCursor(Qt.PointingHandCursor)
    btn_editar.setStyleSheet(estilo_base)
    if ao_editar is not None:
        btn_editar.clicked.connect(ao_editar)

    btn_excluir = QPushButton("✕")
    btn_excluir.setToolTip("Excluir registro")
    btn_excluir.setFixedSize(28, 28)
    btn_excluir.setCursor(Qt.PointingHandCursor)
    btn_excluir.setStyleSheet(estilo_excluir)
    if ao_excluir is not None:
        btn_excluir.clicked.connect(ao_excluir)

    layout.addWidget(btn_editar)
    layout.addWidget(btn_excluir)
    return container


def _preencher_linhas_tabela(
    tabela: QTableWidget,
    colunas: list,
    dados: list,
    coluna_status: int = None,
    ao_editar_linha=None,
    ao_excluir_linha=None,
) -> None:
    """Preenche as linhas de um QTableWidget existente com os dados recebidos."""
    tabela.setRowCount(len(dados))
    tem_coluna_acoes = colunas and colunas[-1].strip().lower() == "ações"

    for row_idx, linha in enumerate(dados):
        tabela.setRowHeight(row_idx, 48)
        for col_idx, valor in enumerate(linha):
            if coluna_status is not None and col_idx == coluna_status:
                item_oculto = QTableWidgetItem("")
                item_oculto.setData(Qt.UserRole, str(valor))
                tabela.setItem(row_idx, col_idx, item_oculto)
                tabela.setCellWidget(row_idx, col_idx, criar_badge_status(str(valor)))
            else:
                item = QTableWidgetItem(str(valor))
                item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
                tabela.setItem(row_idx, col_idx, item)

        if tem_coluna_acoes:
            cb_edit = (lambda _c=False, r=row_idx: ao_editar_linha(r)) if ao_editar_linha else None
            cb_del = (lambda _c=False, r=row_idx: ao_excluir_linha(r)) if ao_excluir_linha else None
            tabela.setCellWidget(row_idx, len(colunas) - 1, criar_acoes_linha(cb_edit, cb_del))


def repopular_tabela(
    tabela: QTableWidget,
    colunas: list,
    dados: list,
    coluna_status: int = None,
    ao_editar_linha=None,
    ao_excluir_linha=None,
) -> None:
    """Limpa e repovoa a tabela com novas linhas vindas da DAO."""
    tabela.setRowCount(0)
    _preencher_linhas_tabela(
        tabela,
        colunas,
        dados,
        coluna_status=coluna_status,
        ao_editar_linha=ao_editar_linha,
        ao_excluir_linha=ao_excluir_linha,
    )


def criar_tabela(
    colunas: list,
    dados: list,
    coluna_status: int = None,
    ao_editar_linha=None,
    ao_excluir_linha=None,
) -> QTableWidget:
    """Constrói e preenche um QTableWidget estilizado."""
    tabela = QTableWidget(0, len(colunas))
    tabela.setObjectName("tabela_dados")
    tabela.setHorizontalHeaderLabels(colunas)
    tabela.verticalHeader().setVisible(False)
    tabela.setEditTriggers(QAbstractItemView.NoEditTriggers)
    tabela.setSelectionBehavior(QAbstractItemView.SelectRows)
    tabela.setSelectionMode(QAbstractItemView.SingleSelection)
    tabela.setShowGrid(False)
    tabela.setAlternatingRowColors(True)

    header = tabela.horizontalHeader()
    header.setDefaultAlignment(Qt.AlignLeft | Qt.AlignVCenter)
    header.setHighlightSections(False)

    tem_coluna_acoes = colunas and colunas[-1].strip().lower() == "ações"
    colunas_compactas = {"id", "matrícula", "ano", "qtd.", "cep", "salário", "cargo", "tipo"}

    for col_idx, nome_col in enumerate(colunas):
        chave_col = nome_col.strip().lower()
        header_item = tabela.horizontalHeaderItem(col_idx)

        if tem_coluna_acoes and col_idx == len(colunas) - 1:
            header.setSectionResizeMode(col_idx, QHeaderView.Fixed)
            tabela.setColumnWidth(col_idx, 96)
            if header_item:
                header_item.setTextAlignment(Qt.AlignCenter)
        elif coluna_status is not None and col_idx == coluna_status:
            header.setSectionResizeMode(col_idx, QHeaderView.Fixed)
            tabela.setColumnWidth(col_idx, 126)
            if header_item:
                header_item.setTextAlignment(Qt.AlignCenter)
        elif col_idx == 0 or chave_col in colunas_compactas:
            header.setSectionResizeMode(col_idx, QHeaderView.ResizeToContents)
        else:
            header.setSectionResizeMode(col_idx, QHeaderView.Stretch)

    _preencher_linhas_tabela(
        tabela,
        colunas,
        dados,
        coluna_status=coluna_status,
        ao_editar_linha=ao_editar_linha,
        ao_excluir_linha=ao_excluir_linha,
    )
    return tabela


def _encontrar_coluna_filtro(tabela: QTableWidget, criterio: str):
    """Retorna o índice da coluna correspondente ao filtro selecionado, ou None."""
    if not criterio or criterio.strip().lower() == "todos":
        return None
    alvo = criterio.strip().lower()
    for col_idx in range(tabela.columnCount()):
        header_item = tabela.horizontalHeaderItem(col_idx)
        if not header_item:
            continue
        titulo_col = header_item.text().strip().lower()
        if titulo_col == alvo or alvo in titulo_col:
            return col_idx
    return None


def filtrar_tabela(tabela: QTableWidget, termo: str, criterio: str = None) -> int:
    """Filtra as linhas da tabela por critério e termo, retornando o total visível."""
    busca = termo.strip().lower()
    col_alvo = _encontrar_coluna_filtro(tabela, criterio)
    colunas_busca = [col_alvo] if col_alvo is not None else range(tabela.columnCount())

    visiveis = 0
    for row_idx in range(tabela.rowCount()):
        if not busca:
            tabela.setRowHidden(row_idx, False)
            visiveis += 1
            continue

        corresponde = False
        for col_idx in colunas_busca:
            item = tabela.item(row_idx, col_idx)
            if not item:
                continue
            texto_celula = item.text() or str(item.data(Qt.UserRole) or "")
            if busca in texto_celula.lower():
                corresponde = True
                break

        tabela.setRowHidden(row_idx, not corresponde)
        if corresponde:
            visiveis += 1

    return visiveis


def _criar_campo_validado(spec: dict) -> tuple:
    """Cria um widget de campo de formulário (QLineEdit ou QComboBox) com label Regex."""
    bloco = QWidget()
    bloco.setObjectName("campo_bloco")
    bloco.setStyleSheet("QWidget#campo_bloco { background: transparent; border: none; }")
    layout = QVBoxLayout(bloco)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(4)

    obrigatorio = spec.get("obrigatorio", True)
    sufixo = " *" if obrigatorio else " (opcional)"
    lbl_titulo = QLabel(f"{spec['rotulo']}{sufixo}")
    lbl_titulo.setStyleSheet(
        f"color: {CORES['texto']}; font-size: 12px; font-weight: bold; border: none;"
    )
    layout.addWidget(lbl_titulo)

    if "opcoes" in spec:
        widget = QComboBox()
        widget.setObjectName("combo_form")
        widget.addItems(spec["opcoes"])
        widget.setFixedHeight(36)
        layout.addWidget(widget)

        lbl_msg = QLabel("✓ Seleção válida")
        lbl_msg.setStyleSheet(
            f"color: {CORES['sucesso_texto']}; font-size: 11px; border: none;"
        )
        layout.addWidget(lbl_msg)

        def validar_combo(forcar: bool = False):
            return True

        return bloco, widget, validar_combo, lambda: widget.setCurrentIndex(0), None, lbl_msg

    campo = QLineEdit()
    campo.setObjectName(f"campo_{spec['nome']}")
    campo.setPlaceholderText(spec.get("placeholder", ""))
    campo.setFixedHeight(36)
    if spec.get("senha"):
        campo.setEchoMode(QLineEdit.Password)

    regra = spec.get("regra")
    if regra in VALIDADORES_DIGITACAO:
        padrao_dig = VALIDADORES_DIGITACAO[regra]
        campo.setValidator(QRegularExpressionValidator(QRegularExpression(padrao_dig), campo))
    if regra in LIMITES_CAMPO:
        campo.setMaxLength(LIMITES_CAMPO[regra])

    campo.setStyleSheet(_estilo_input("neutro"))
    btn_cep = None
    if spec.get("botao_cep"):
        linha_cep = QHBoxLayout()
        linha_cep.setSpacing(8)
        btn_cep = QPushButton("Buscar CEP")
        btn_cep.setObjectName("btn_secundario")
        btn_cep.setFixedHeight(36)
        btn_cep.setCursor(Qt.PointingHandCursor)
        linha_cep.addWidget(campo, 1)
        linha_cep.addWidget(btn_cep)
        layout.addLayout(linha_cep)
    else:
        layout.addWidget(campo)

    dica_inicial = spec.get("dica") or _dica_limpa(regra)
    lbl_msg = QLabel(dica_inicial)
    lbl_msg.setWordWrap(True)
    lbl_msg.setContentsMargins(0, 2, 0, 0)
    lbl_msg.setStyleSheet(
        f"color: {CORES['texto_suave']}; font-size: 11px; border: none;"
    )
    layout.addWidget(lbl_msg)

    def validar_campo(forcar: bool = False) -> bool:
        texto = campo.text()
        if not texto.strip() and not forcar:
            campo.setStyleSheet(_estilo_input("neutro"))
            lbl_msg.setText(dica_inicial)
            lbl_msg.setStyleSheet(
                f"color: {CORES['texto_suave']}; font-size: 11px; border: none;"
            )
            return not obrigatorio

        valido, msg = validar_valor_regex(regra, texto, obrigatorio=obrigatorio)
        if valido:
            campo.setStyleSheet(_estilo_input("valido"))
            lbl_msg.setText(msg)
            lbl_msg.setStyleSheet(
                f"color: {CORES['sucesso_texto']}; font-size: 11px; font-weight: bold; border: none;"
            )
        else:
            campo.setStyleSheet(_estilo_input("invalido"))
            lbl_msg.setText(f"✕ {msg}")
            lbl_msg.setStyleSheet(
                f"color: {CORES['erro_texto']}; font-size: 11px; font-weight: bold; border: none;"
            )
        return valido

    def limpar_campo():
        campo.clear()
        campo.setStyleSheet(_estilo_input("neutro"))
        lbl_msg.setText(dica_inicial)
        lbl_msg.setStyleSheet(
            f"color: {CORES['texto_suave']}; font-size: 11px; border: none;"
        )

    campo.textChanged.connect(lambda _t: validar_campo(forcar=False))
    return bloco, campo, validar_campo, limpar_campo, btn_cep, lbl_msg


def _criar_banner_resultado() -> QLabel:
    """Cria um banner oculto inicialmente para feedback de validação de formulário."""
    banner = QLabel("")
    banner.setWordWrap(True)
    banner.setVisible(False)
    return banner


def _atualizar_banner(
    banner: QLabel,
    valido: bool,
    msg_ok: str,
    invalidos: int = 0,
    msg_erro: str = None,
) -> None:
    """Exibe feedback visual verde ou vermelho no banner do card."""
    banner.setVisible(True)
    if valido:
        banner.setText(msg_ok)
        banner.setStyleSheet(
            f"background-color: {CORES['sucesso_bg']}; color: {CORES['sucesso_texto']}; "
            f"border: 1px solid {CORES['sucesso_borda']}; border-radius: 6px; "
            f"padding: 10px 14px; font-size: 12px; font-weight: bold;"
        )
    else:
        texto_erro = msg_erro or (
            f"✕ Existem {invalidos} campo(s) inválido(s). "
            "Corrija os itens destacados em vermelho."
        )
        banner.setText(texto_erro)
        banner.setStyleSheet(
            f"background-color: {CORES['erro_bg']}; color: {CORES['erro_texto']}; "
            f"border: 1px solid {CORES['erro_borda']}; border-radius: 6px; "
            f"padding: 10px 14px; font-size: 12px; font-weight: bold;"
        )


def _extrair_valores_form(mapa_campos: dict) -> dict:
    """Coleta os valores atuais de QLineEdit e QComboBox do formulário."""
    valores = {}
    for nome, widget in mapa_campos.items():
        if isinstance(widget, QLineEdit):
            valores[nome] = widget.text().strip()
        elif isinstance(widget, QComboBox):
            valores[nome] = widget.currentText().strip()
    return valores


def _conectar_busca_cep(campo_cep: QLineEdit, btn_cep: QPushButton, lbl_msg: QLabel, mapa_campos: dict) -> None:
    """Liga o botão Buscar CEP à função verCep para preencher UF, cidade, bairro e logradouro."""
    def ao_buscar_cep():
        cep = campo_cep.text().strip()
        valido, msg = validar_valor_regex("cep", cep, obrigatorio=True)
        if not valido:
            campo_cep.setStyleSheet(_estilo_input("invalido"))
            lbl_msg.setText(f"✕ {msg}")
            lbl_msg.setStyleSheet(
                f"color: {CORES['erro_texto']}; font-size: 11px; font-weight: bold; border: none;"
            )
            return

        from dao.viaCep import verCep
        endereco = verCep(cep)
        if endereco is None:
            campo_cep.setStyleSheet(_estilo_input("invalido"))
            lbl_msg.setText("✕ CEP não encontrado na API ViaCEP.")
            lbl_msg.setStyleSheet(
                f"color: {CORES['erro_texto']}; font-size: 11px; font-weight: bold; border: none;"
            )
            return

        preenchimentos = {
            "uf":         endereco.getUf(),
            "cidade":     endereco.getCidade(),
            "bairro":     endereco.getBairro(),
            "logradouro": endereco.getLogradouro(),
        }
        for chave, valor in preenchimentos.items():
            widget = mapa_campos.get(chave)
            if isinstance(widget, QLineEdit) and valor:
                widget.setText(valor)

        campo_cep.setStyleSheet(_estilo_input("valido"))
        lbl_msg.setText("✓ Endereço preenchido via ViaCEP")
        lbl_msg.setStyleSheet(
            f"color: {CORES['sucesso_texto']}; font-size: 11px; font-weight: bold; border: none;"
        )

    btn_cep.clicked.connect(ao_buscar_cep)


def _criar_aba_cadastro(
    secoes_cadastro: list,
    texto_botao: str,
    ao_cadastrar=None,
    ao_pos_cadastro=None,
) -> tuple:
    """Constrói a aba de Cadastro com validação em tempo real e callback opcional."""
    scroll = QScrollArea()
    scroll.setWidgetResizable(True)

    container = QWidget()
    container.setObjectName("scroll_conteudo")
    container.setStyleSheet("QWidget#scroll_conteudo { background: transparent; }")
    layout_root = QVBoxLayout(container)
    layout_root.setContentsMargins(0, 0, 6, 0)
    layout_root.setSpacing(14)

    validadores = []
    limpadores = []
    mapa_campos = {}
    ceps_para_conectar = []

    for titulo_grupo, campos in secoes_cadastro:
        card = QFrame()
        card.setObjectName("card_form")
        layout_card = QVBoxLayout(card)
        layout_card.setContentsMargins(18, 16, 18, 16)
        layout_card.setSpacing(12)

        lbl_grupo = QLabel(titulo_grupo)
        lbl_grupo.setStyleSheet(
            f"color: {CORES['madeira']}; font-family: {FONTE_TITULO}; "
            f"font-size: 16px; font-weight: bold; border: none;"
        )
        layout_card.addWidget(lbl_grupo)

        grid = QGridLayout()
        grid.setHorizontalSpacing(16)
        grid.setVerticalSpacing(12)

        for idx, spec in enumerate(campos):
            bloco, widget, fn_val, fn_limp, btn_cep, lbl_msg = _criar_campo_validado(spec)
            row = idx // 2
            col = idx % 2
            grid.addWidget(bloco, row, col)
            validadores.append(fn_val)
            limpadores.append(fn_limp)
            mapa_campos[spec["nome"]] = widget
            if btn_cep is not None:
                ceps_para_conectar.append((widget, btn_cep, lbl_msg))

        layout_card.addLayout(grid)
        layout_root.addWidget(card)

    for campo_cep, btn_cep, lbl_msg in ceps_para_conectar:
        _conectar_busca_cep(campo_cep, btn_cep, lbl_msg, mapa_campos)

    banner = _criar_banner_resultado()
    layout_root.addWidget(banner)

    barra_botoes = QHBoxLayout()
    barra_botoes.setSpacing(10)

    btn_limpar = QPushButton("Limpar Campos")
    btn_limpar.setObjectName("btn_secundario")
    btn_limpar.setFixedHeight(38)
    btn_limpar.setCursor(Qt.PointingHandCursor)

    btn_validar = QPushButton(f"Validar e {texto_botao.replace('+ ', '')}")
    btn_validar.setObjectName("btn_acao")
    btn_validar.setFixedHeight(38)
    btn_validar.setCursor(Qt.PointingHandCursor)

    barra_botoes.addStretch()
    barra_botoes.addWidget(btn_limpar)
    barra_botoes.addWidget(btn_validar)
    layout_root.addLayout(barra_botoes)
    layout_root.addStretch()

    def ao_validar():
        resultados = [fn(forcar=True) for fn in validadores]
        invalidos = resultados.count(False)
        if invalidos > 0:
            _atualizar_banner(banner, False, "", invalidos=invalidos)
            return

        if ao_cadastrar is None:
            _atualizar_banner(
                banner,
                True,
                "✓ Todos os campos estão válidos! (prévia visual sem DAO)",
            )
            return

        ok, msg = ao_cadastrar(_extrair_valores_form(mapa_campos))
        _atualizar_banner(banner, ok, f"✓ {msg}", msg_erro=f"✕ {msg}")
        if ok and ao_pos_cadastro is not None:
            ao_pos_cadastro()

    def ao_limpar():
        for fn in limpadores:
            fn()
        banner.setVisible(False)

    btn_validar.clicked.connect(ao_validar)
    btn_limpar.clicked.connect(ao_limpar)

    scroll.setWidget(container)
    return scroll, mapa_campos


def _criar_aba_operacoes(operacoes: list, ao_operar=None, ao_pos_operacao=None) -> QScrollArea:
    """Constrói a aba de Operações da seção com mini-formulários validados."""
    scroll = QScrollArea()
    scroll.setWidgetResizable(True)

    container = QWidget()
    container.setObjectName("scroll_conteudo")
    container.setStyleSheet("QWidget#scroll_conteudo { background: transparent; }")
    layout_root = QVBoxLayout(container)
    layout_root.setContentsMargins(0, 0, 6, 0)
    layout_root.setSpacing(12)

    for titulo_op, desc_op, texto_btn, campos in operacoes:
        card = QFrame()
        card.setObjectName("card_form")
        layout_card = QVBoxLayout(card)
        layout_card.setContentsMargins(18, 14, 18, 14)
        layout_card.setSpacing(10)

        cab = QHBoxLayout()
        col_txt = QVBoxLayout()
        col_txt.setSpacing(2)

        lbl_tit = QLabel(titulo_op)
        lbl_tit.setStyleSheet(
            f"color: {CORES['madeira']}; font-family: {FONTE_TITULO}; "
            f"font-size: 15px; font-weight: bold; border: none;"
        )
        lbl_desc = QLabel(desc_op)
        lbl_desc.setStyleSheet(
            f"color: {CORES['texto_suave']}; font-size: 12px; border: none;"
        )
        col_txt.addWidget(lbl_tit)
        col_txt.addWidget(lbl_desc)

        btn_exec = QPushButton(texto_btn)
        btn_exec.setObjectName("btn_acao")
        btn_exec.setFixedHeight(36)
        btn_exec.setCursor(Qt.PointingHandCursor)

        cab.addLayout(col_txt, 1)
        cab.addWidget(btn_exec)
        layout_card.addLayout(cab)

        grid = QGridLayout()
        grid.setHorizontalSpacing(14)
        grid.setVerticalSpacing(10)
        vals_op = []
        mapa_op = {}
        for idx, spec in enumerate(campos):
            bloco, widget, fn_val, _fn_limp, _btn_cep, _lbl_msg = _criar_campo_validado(spec)
            grid.addWidget(bloco, idx // 2, idx % 2)
            vals_op.append(fn_val)
            mapa_op[spec["nome"]] = widget
        layout_card.addLayout(grid)

        banner = _criar_banner_resultado()
        layout_card.addWidget(banner)

        def criar_handler(lista_vals, mapa_ref, banner_ref, nome_op):
            def _exec():
                res = [f(forcar=True) for f in lista_vals]
                inv = res.count(False)
                if inv > 0:
                    _atualizar_banner(banner_ref, False, "", invalidos=inv)
                    return

                if ao_operar is None:
                    _atualizar_banner(
                        banner_ref,
                        True,
                        f"✓ Dados da operação '{nome_op}' validados! (sem DAO conectado)",
                    )
                    return

                ok, msg = ao_operar(nome_op, _extrair_valores_form(mapa_ref))
                _atualizar_banner(banner_ref, ok, f"✓ {msg}", msg_erro=f"✕ {msg}")
                if ok and ao_pos_operacao is not None:
                    ao_pos_operacao()
            return _exec

        btn_exec.clicked.connect(criar_handler(vals_op, mapa_op, banner, titulo_op))
        layout_root.addWidget(card)

    layout_root.addStretch()
    scroll.setWidget(container)
    return scroll


def criar_tela_padrao(
    titulo: str,
    subtitulo: str,
    placeholder_busca: str,
    texto_botao_novo: str,
    colunas: list,
    dados: list,
    coluna_status: int = None,
    filtros: list = None,
    secoes_cadastro: list = None,
    operacoes: list = None,
    ao_buscar=None,
    ao_cadastrar=None,
    ao_excluir=None,
    ao_operar=None,
) -> QWidget:
    """Monta a tela completa com abas Consultar, Novo Cadastro e Operações."""
    tela = QWidget()

    layout = QVBoxLayout(tela)
    layout.setContentsMargins(36, 24, 36, 24)
    layout.setSpacing(0)

    cabecalho, lbl_contador = criar_cabecalho(titulo, subtitulo)
    layout.addLayout(cabecalho)
    layout.addSpacing(12)
    layout.addLayout(criar_divisor_duplo())
    layout.addSpacing(14)

    # ── Barra de abas segmentadas ─────────────────────
    barra_abas = QHBoxLayout()
    barra_abas.setSpacing(8)

    nomes_abas = ["Consultar e Buscar"]
    if secoes_cadastro:
        nomes_abas.append("Novo Cadastro")
    if operacoes:
        nomes_abas.append("Operações da Seção")

    botoes_aba = []
    pilha_abas = QStackedWidget()

    def trocar_aba(indice: int):
        pilha_abas.setCurrentIndex(indice)
        for i, b in enumerate(botoes_aba):
            b.setChecked(i == indice)

    for idx_aba, nome_aba in enumerate(nomes_abas):
        btn_aba = QPushButton(nome_aba)
        btn_aba.setObjectName("btn_aba")
        btn_aba.setCheckable(True)
        btn_aba.setFixedHeight(36)
        btn_aba.setCursor(Qt.PointingHandCursor)
        btn_aba.clicked.connect(lambda _c, i=idx_aba: trocar_aba(i))
        botoes_aba.append(btn_aba)
        barra_abas.addWidget(btn_aba)

    barra_abas.addStretch()
    if botoes_aba:
        botoes_aba[0].setChecked(True)

    layout.addLayout(barra_abas)
    layout.addSpacing(14)

    # ── Aba 0: Consultar e Buscar ─────────────────────
    aba_consulta = QWidget()
    layout_consulta = QVBoxLayout(aba_consulta)
    layout_consulta.setContentsMargins(0, 0, 0, 0)
    layout_consulta.setSpacing(14)

    card_busca, combo_filtro, campo_busca, btn_buscar, btn_limpar, btn_novo, lbl_regex_busca = criar_linha_busca(
        placeholder=placeholder_busca,
        texto_novo=texto_botao_novo,
        filtros=filtros,
    )
    layout_consulta.addWidget(card_busca)

    banner_consulta = _criar_banner_resultado()
    layout_consulta.addWidget(banner_consulta)

    card_tabela = QFrame()
    card_tabela.setObjectName("card_tabela")
    layout_card = QVBoxLayout(card_tabela)
    layout_card.setContentsMargins(0, 0, 0, 0)
    layout_card.setSpacing(0)

    mapa_campos_cadastro = {}
    total_registros = len(dados)

    def atualizar_contadores(visiveis: int):
        sufixo = "registro" if total_registros == 1 else "registros"
        if visiveis == total_registros:
            lbl_contador.setText(f"{total_registros} {sufixo}")
            lbl_resumo.setText(f"Exibindo {total_registros} de {total_registros} {sufixo}")
        else:
            lbl_contador.setText(f"{visiveis} de {total_registros}")
            lbl_resumo.setText(f"Exibindo {visiveis} de {total_registros} {sufixo} filtrados")

        sem_resultados = visiveis == 0
        tabela.setVisible(not sem_resultados)
        lbl_vazio.setVisible(sem_resultados)

    def ao_editar_linha(row_idx: int):
        if not secoes_cadastro:
            return
        for col_idx in range(len(colunas) - 1):
            header_item = tabela.horizontalHeaderItem(col_idx)
            item = tabela.item(row_idx, col_idx)
            if not header_item or not item:
                continue
            chave_col = header_item.text().strip().lower()
            valor = item.text()
            for nome_campo, widget in mapa_campos_cadastro.items():
                if nome_campo == chave_col or (nome_campo == "email" and chave_col == "e-mail"):
                    if isinstance(widget, QLineEdit):
                        widget.setText(valor)
        trocar_aba(1)

    def ao_excluir_linha(row_idx: int):
        if ao_excluir is None:
            return
        item_id = tabela.item(row_idx, 0)
        if not item_id:
            return
        id_reg = item_id.text().strip()
        linha_vals = [
            (tabela.item(row_idx, c).text() if tabela.item(row_idx, c) else "")
            for c in range(len(colunas) - 1)
        ]
        resposta = QMessageBox.question(
            tela,
            f"Excluir {titulo}",
            f"Deseja realmente excluir o registro ID {id_reg}?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if resposta != QMessageBox.Yes:
            return
        ok, msg = ao_excluir(id_reg, linha_vals)
        _atualizar_banner(banner_consulta, ok, f"✓ {msg}", msg_erro=f"✕ {msg}")
        if ok:
            executar_busca()

    tabela = criar_tabela(
        colunas=colunas,
        dados=dados,
        coluna_status=coluna_status,
        ao_editar_linha=ao_editar_linha,
        ao_excluir_linha=ao_excluir_linha,
    )
    layout_card.addWidget(tabela, 1)

    lbl_vazio = QLabel("Nenhum registro encontrado para o filtro informado.")
    lbl_vazio.setAlignment(Qt.AlignCenter)
    lbl_vazio.setStyleSheet(
        f"color: {CORES['texto_suave']}; font-family: {FONTE_TITULO}; "
        f"font-size: 14px; font-style: italic; padding: 24px; border: none;"
    )
    lbl_vazio.setVisible(False)
    layout_card.addWidget(lbl_vazio)

    rodape_card = QFrame()
    rodape_card.setStyleSheet(
        f"background-color: {CORES['cabecalho_tabela']}; "
        f"border: none; border-top: 1px solid {CORES['borda']}; "
        f"border-bottom-left-radius: 10px; border-bottom-right-radius: 10px;"
    )
    layout_rodape = QHBoxLayout(rodape_card)
    layout_rodape.setContentsMargins(16, 8, 16, 8)

    lbl_resumo = QLabel("")
    lbl_resumo.setStyleSheet(f"color: {CORES['texto_suave']}; font-size: 12px; border: none;")

    texto_modo = (
        "Conectado à DAO · clique em Buscar para consultar o banco"
        if ao_buscar is not None
        else "Pré-visualização visual · sem DAO conectado"
    )
    lbl_modo = QLabel(texto_modo)
    lbl_modo.setStyleSheet(
        f"color: {CORES['texto_suave']}; font-size: 11px; font-style: italic; border: none;"
    )

    layout_rodape.addWidget(lbl_resumo)
    layout_rodape.addStretch()
    layout_rodape.addWidget(lbl_modo)
    layout_card.addWidget(rodape_card)

    layout_consulta.addWidget(card_tabela, 1)
    pilha_abas.addWidget(aba_consulta)

    def executar_busca():
        nonlocal total_registros
        criterio = combo_filtro.currentText() if combo_filtro else "Todos"
        termo = campo_busca.text()
        atualizar_regex_busca()

        if ao_buscar is None:
            visiveis = filtrar_tabela(tabela, termo, criterio)
            atualizar_contadores(visiveis)
            return

        ok, novas_linhas, msg_erro = ao_buscar(criterio, termo)
        if not ok:
            _atualizar_banner(banner_consulta, False, "", msg_erro=f"✕ {msg_erro}")
            return

        banner_consulta.setVisible(False)
        repopular_tabela(
            tabela,
            colunas,
            novas_linhas,
            coluna_status=coluna_status,
            ao_editar_linha=ao_editar_linha,
            ao_excluir_linha=ao_excluir_linha,
        )
        total_registros = len(novas_linhas)
        atualizar_contadores(total_registros)

    # ── Aba 1: Cadastro ───────────────────────────────
    if secoes_cadastro:
        aba_cadastro, mapa_campos_cadastro = _criar_aba_cadastro(
            secoes_cadastro,
            texto_botao_novo,
            ao_cadastrar=ao_cadastrar,
            ao_pos_cadastro=(executar_busca if ao_buscar else None),
        )
        pilha_abas.addWidget(aba_cadastro)
        btn_novo.clicked.connect(lambda: trocar_aba(1))

    # ── Aba 2: Operações ──────────────────────────────
    if operacoes:
        aba_operacoes = _criar_aba_operacoes(
            operacoes,
            ao_operar=ao_operar,
            ao_pos_operacao=(executar_busca if ao_buscar else None),
        )
        pilha_abas.addWidget(aba_operacoes)

    layout.addWidget(pilha_abas, 1)

    def atualizar_regex_busca():
        criterio = combo_filtro.currentText() if combo_filtro else "Todos"
        chave = criterio.strip().lower()
        regra = MAPA_FILTRO_REGEX.get(chave)
        texto = campo_busca.text().strip()

        if not regra:
            campo_busca.setStyleSheet(_estilo_input("neutro"))
            lbl_regex_busca.setText(
                "Filtro livre · digite qualquer termo para pesquisar na tabela."
            )
            lbl_regex_busca.setStyleSheet(
                f"color: {CORES['texto_suave']}; font-size: 11px; border: none; padding-left: 2px;"
            )
            return

        if not texto:
            campo_busca.setStyleSheet(_estilo_input("neutro"))
            lbl_regex_busca.setText(f"Formato esperado ({criterio}): {_dica_limpa(regra)}")
            lbl_regex_busca.setStyleSheet(
                f"color: {CORES['texto_suave']}; font-size: 11px; border: none; padding-left: 2px;"
            )
            return

        valido, msg = validar_valor_regex(regra, texto, obrigatorio=False)
        if valido:
            campo_busca.setStyleSheet(_estilo_input("valido"))
            lbl_regex_busca.setText(f"{msg} ({criterio})")
            lbl_regex_busca.setStyleSheet(
                f"color: {CORES['sucesso_texto']}; font-size: 11px; font-weight: bold; border: none; padding-left: 2px;"
            )
        else:
            campo_busca.setStyleSheet(_estilo_input("invalido"))
            lbl_regex_busca.setText(f"✕ {msg}")
            lbl_regex_busca.setStyleSheet(
                f"color: {CORES['erro_texto']}; font-size: 11px; font-weight: bold; border: none; padding-left: 2px;"
            )

    def aplicar_filtro_local():
        criterio = combo_filtro.currentText() if combo_filtro else None
        atualizar_regex_busca()
        visiveis = filtrar_tabela(tabela, campo_busca.text(), criterio)
        atualizar_contadores(visiveis)

    def limpar_filtro():
        campo_busca.clear()
        if combo_filtro:
            combo_filtro.setCurrentIndex(0)
        banner_consulta.setVisible(False)
        if ao_buscar is not None:
            executar_busca()
        else:
            aplicar_filtro_local()

    def ao_mudar_filtro(texto_filtro: str):
        if texto_filtro.strip().lower() == "todos":
            campo_busca.setPlaceholderText("Digite para buscar na lista...")
        else:
            campo_busca.setPlaceholderText(f"Buscar por {texto_filtro}...")
        aplicar_filtro_local()

    if combo_filtro:
        combo_filtro.currentTextChanged.connect(ao_mudar_filtro)
        ao_mudar_filtro(combo_filtro.currentText())

    campo_busca.textChanged.connect(lambda _texto: aplicar_filtro_local())
    campo_busca.returnPressed.connect(executar_busca)
    btn_buscar.clicked.connect(executar_busca)
    btn_limpar.clicked.connect(limpar_filtro)

    atualizar_contadores(total_registros)
    atualizar_regex_busca()
    return tela
