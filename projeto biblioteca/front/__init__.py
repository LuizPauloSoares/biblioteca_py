"""
Pacote front — módulos de interface gráfica (PyQt5) da Biblioteca.
"""

from front.estilo import CORES, ESTILO_GLOBAL
from front.validacao import REGRAS_REGEX, validar_valor_regex
from front.menu_lateral import criar_menu_lateral, navegar_para, marcar_ativo
from front.tela_clientes import criar_tela_clientes
from front.tela_funcionarios import criar_tela_funcionarios
from front.tela_livros import criar_tela_livros
from front.tela_enderecos import criar_tela_enderecos
from front.tela_telefones import criar_tela_telefones

__all__ = [
    "CORES",
    "ESTILO_GLOBAL",
    "REGRAS_REGEX",
    "validar_valor_regex",
    "criar_menu_lateral",
    "navegar_para",
    "marcar_ativo",
    "criar_tela_clientes",
    "criar_tela_funcionarios",
    "criar_tela_livros",
    "criar_tela_enderecos",
    "criar_tela_telefones",
]
