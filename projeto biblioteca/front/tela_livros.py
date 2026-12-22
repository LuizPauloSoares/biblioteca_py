"""
Tela de Livros — consulta, cadastro com Regex e operações de acervo/empréstimo.
Sem integração com DAO nesta etapa.
"""

from PyQt5.QtWidgets import QWidget

from front.componentes import criar_tela_padrao
from front.integracao import (
    buscar_livros,
    cadastrar_livro,
    excluir_livro,
    operar_livro,
)


def criar_tela_livros() -> QWidget:
    """Constrói e devolve o QWidget da seção de Livros."""
    colunas = ["ID", "Título", "Autor", "Gênero", "Ano", "Qtd.", "Status", "Ações"]
    dados = [
        ["1", "Dom Casmurro",           "Machado de Assis", "Romance",  "1899", "5", "disponível"],
        ["2", "Grande Sertão: Veredas", "Guimarães Rosa",   "Ficção",   "1956", "2", "disponível"],
        ["3", "O Cortiço",              "Aluísio Azevedo",  "Realismo", "1890", "0", "esgotado"],
        ["4", "Capitães da Areia",      "Jorge Amado",      "Romance",  "1937", "3", "disponível"],
    ]

    filtros = ["Todos", "Título", "ID", "Autor", "Editora", "Gênero", "Ano"]

    secoes_cadastro = [
        (
            "Dados da Obra",
            [
                {"nome": "titulo",         "rotulo": "Título",            "placeholder": "Ex.: Dom Casmurro",     "regra": "titulo"},
                {"nome": "autor",          "rotulo": "Autor",             "placeholder": "Ex.: Machado de Assis", "regra": "autor"},
                {"nome": "editora",        "rotulo": "Editora",           "placeholder": "Ex.: Companhia das Letras", "regra": "editora"},
                {"nome": "genero",         "rotulo": "Gênero Literário",  "placeholder": "Ex.: Romance",          "regra": "genero"},
                {"nome": "ano_lancamento", "rotulo": "Ano de Lançamento", "placeholder": "Ex.: 1899",             "regra": "ano"},
                {"nome": "qnt_livro",      "rotulo": "Quantidade",        "placeholder": "Ex.: 5",                "regra": "quantidade"},
            ],
        ),
    ]

    operacoes = [
        (
            "Emprestar Livro",
            "Registra a saída de um exemplar para um cliente",
            "Validar Empréstimo",
            [
                {"nome": "id_livro",       "rotulo": "ID do Livro",       "placeholder": "Ex.: 1",   "regra": "id"},
                {"nome": "id_cliente",     "rotulo": "ID do Cliente",     "placeholder": "Ex.: 2",   "regra": "id"},
                {"nome": "id_funcionario", "rotulo": "Matrícula Func.",   "placeholder": "Ex.: 101", "regra": "id"},
            ],
        ),
        (
            "Devolver Livro",
            "Registra a devolução do exemplar ao acervo",
            "Validar Devolução",
            [
                {"nome": "id_livro",   "rotulo": "ID do Livro",   "placeholder": "Ex.: 1", "regra": "id"},
                {"nome": "id_cliente", "rotulo": "ID do Cliente", "placeholder": "Ex.: 2", "regra": "id"},
            ],
        ),
        (
            "Atualizar Quantidade em Estoque",
            "Ajusta o número de exemplares disponíveis",
            "Validar Estoque",
            [
                {"nome": "id_livro", "rotulo": "ID do Livro",      "placeholder": "Ex.: 3", "regra": "id"},
                {"nome": "qnt",      "rotulo": "Nova Quantidade",  "placeholder": "Ex.: 4", "regra": "quantidade"},
            ],
        ),
    ]

    return criar_tela_padrao(
        titulo="Livros",
        subtitulo="Controle o acervo e a disponibilidade de exemplares",
        placeholder_busca="Digite para buscar na lista...",
        texto_botao_novo="+ Novo Livro",
        colunas=colunas,
        dados=dados,
        coluna_status=6,
        filtros=filtros,
        secoes_cadastro=secoes_cadastro,
        operacoes=operacoes,
        ao_buscar=buscar_livros,
        ao_cadastrar=cadastrar_livro,
        ao_excluir=excluir_livro,
        ao_operar=operar_livro,
    )
