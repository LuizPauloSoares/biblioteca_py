"""
Tela de Telefones — consulta, cadastro com Regex e atualização de contatos.
Sem integração com DAO nesta etapa.
"""

from PyQt5.QtWidgets import QWidget

from front.componentes import criar_tela_padrao
from front.integracao import (
    buscar_telefones,
    cadastrar_telefone,
    excluir_telefone,
    operar_telefone,
)
from front.validacao import campos_telefone


def criar_tela_telefones() -> QWidget:
    """Constrói e devolve o QWidget da seção de Telefones."""
    colunas = ["ID", "Nome", "Tipo", "Número", "Status", "Ações"]
    dados = [
        ["1", "Maria Souza", "Celular",   "(11) 98765-4321", "ativo"],
        ["2", "João Lima",   "Fixo",      "(11) 3456-7890",  "inativo"],
        ["3", "Ana Pereira", "Comercial", "(11) 99123-4567", "ativo"],
        ["4", "Carlos Dias", "Recado",    "(19) 98234-5678", "ativo"],
    ]

    filtros = ["Número", "Nome", "Tipo", "Status"]

    secoes_cadastro = [
        ("Cadastrar Novo Telefone", campos_telefone(incluir_id_usuario=True)),
    ]

    operacoes = [
        (
            "Atualizar Número e Tipo",
            "Altera o número e a categoria de um telefone existente",
            "Validar Telefone",
            [
                {"nome": "id_telefone", "rotulo": "ID do Telefone", "placeholder": "Ex.: 1",              "regra": "id"},
                {"nome": "tipo",        "rotulo": "Tipo",           "opcoes": ["Celular", "Fixo", "Comercial", "Recado"]},
                {"nome": "telefone",    "rotulo": "Novo Número",    "placeholder": "(11) 98765-4321",     "regra": "telefone"},
            ],
        ),
        (
            "Atualizar Status do Telefone",
            "Ativa ou desativa um contato telefônico",
            "Validar Status",
            [
                {"nome": "id_telefone", "rotulo": "ID do Telefone", "placeholder": "Ex.: 2", "regra": "id"},
                {"nome": "status",      "rotulo": "Status",         "opcoes": ["ativo", "inativo"]},
            ],
        ),
    ]

    return criar_tela_padrao(
        titulo="Telefones",
        subtitulo="Gerencie os contatos telefônicos cadastrados",
        placeholder_busca="Digite para buscar na lista...",
        texto_botao_novo="+ Novo Telefone",
        colunas=colunas,
        dados=dados,
        coluna_status=4,
        filtros=filtros,
        secoes_cadastro=secoes_cadastro,
        operacoes=operacoes,
        ao_buscar=buscar_telefones,
        ao_cadastrar=cadastrar_telefone,
        ao_excluir=excluir_telefone,
        ao_operar=operar_telefone,
    )
