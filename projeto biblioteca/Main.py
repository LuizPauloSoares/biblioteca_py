"""
╔══════════════════════════════════════════════════════╗
║         SISTEMA DE BIBLIOTECA — INTERFACE GRÁFICA    ║
║         PyQt5 — versão PROCEDURAL modularizada       ║
╚══════════════════════════════════════════════════════╝

ATENÇÃO: Este arquivo conecta o ponto de entrada da aplicação
aos módulos visuais em front/.
Nenhuma lógica de DAO ou banco de dados foi alterada.
"""

import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QHBoxLayout, QStackedWidget
)

from front import (
    ESTILO_GLOBAL,
    criar_menu_lateral,
    criar_tela_clientes,
    criar_tela_funcionarios,
    criar_tela_livros,
    criar_tela_enderecos,
    criar_tela_telefones,
)

janela = None
paginas = None


def construir_janela() -> QMainWindow:
    """Constrói a janela principal conectando o menu lateral às telas de front/."""
    global janela, paginas

    janela = QMainWindow()
    janela.setWindowTitle("Sistema de Biblioteca")
    janela.setMinimumSize(960, 620)
    janela.resize(1100, 720)
    janela.setStyleSheet(ESTILO_GLOBAL)

    central = QWidget()
    janela.setCentralWidget(central)

    layout_raiz = QHBoxLayout(central)
    layout_raiz.setContentsMargins(0, 0, 0, 0)
    layout_raiz.setSpacing(0)

    paginas = QStackedWidget()
    for tela in (
        criar_tela_clientes(),
        criar_tela_funcionarios(),
        criar_tela_livros(),
        criar_tela_enderecos(),
        criar_tela_telefones(),
    ):
        paginas.addWidget(tela)

    menu = criar_menu_lateral(paginas)

    layout_raiz.addWidget(menu)
    layout_raiz.addWidget(paginas)

    return janela


def main() -> None:
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    construir_janela()
    janela.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
