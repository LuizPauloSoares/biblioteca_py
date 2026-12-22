"""
Tela de Clientes — tela modelo do front-end da Biblioteca.
Inclui consulta com filtro Regex, formulário de cadastro completo e operações da seção.
Sem integração com DAO nesta etapa.
"""

from PyQt5.QtWidgets import QWidget

from front.componentes import criar_tela_padrao
from front.integracao import (
    buscar_clientes,
    cadastrar_cliente,
    excluir_cliente,
    operar_cliente,
)
from front.validacao import campos_dados_pessoais, campos_telefone, campos_endereco


def criar_tela_clientes() -> QWidget:
    """Constrói e devolve o QWidget da seção de Clientes."""
    colunas = ["ID", "Nome", "E-mail", "Status", "Ações"]
    dados = [
        ["1", "Maria Souza", "maria@gmail.com",  "ativo"],
        ["2", "João Lima",   "joao@outlook.com", "bloqueado"],
        ["3", "Ana Pereira", "ana@hotmail.com",  "ativo"],
        ["4", "Carlos Dias", "carlos@yahoo.com", "ativo"],
    ]

    filtros = ["Todos", "Nome", "E-mail", "CPF", "Nascimento"]

    secoes_cadastro = [
        ("Dados Pessoais do Cliente", campos_dados_pessoais()),
        ("Contato Telefônico",        campos_telefone()),
        ("Endereço Residencial",      campos_endereco(incluir_residencia=True)),
    ]

    operacoes = [
        (
            "Atualizar Status do Cliente",
            "Ativa ou bloqueia o cadastro de um cliente pelo ID",
            "Validar Status",
            [
                {"nome": "id_cliente", "rotulo": "ID do Cliente", "placeholder": "Ex.: 1", "regra": "id"},
                {"nome": "status",     "rotulo": "Novo Status",   "opcoes": ["ativo", "bloqueado"]},
            ],
        ),
        (
            "Atualizar E-mail e Senha",
            "Altera as credenciais de acesso do cliente",
            "Validar Credenciais",
            [
                {"nome": "id_cliente", "rotulo": "ID do Cliente", "placeholder": "Ex.: 1",              "regra": "id"},
                {"nome": "email",      "rotulo": "Novo E-mail",   "placeholder": "novo@gmail.com",       "regra": "email"},
                {"nome": "senha",      "rotulo": "Nova Senha",    "placeholder": "Mín. 6 chars + símbolo","regra": "senha", "senha": True},
            ],
        ),
        (
            "Redefinir Apenas a Senha",
            "Atualiza somente a senha do cliente informado",
            "Validar Senha",
            [
                {"nome": "id_cliente", "rotulo": "ID do Cliente", "placeholder": "Ex.: 1",               "regra": "id"},
                {"nome": "senha",      "rotulo": "Nova Senha",    "placeholder": "Mín. 6 chars + símbolo","regra": "senha", "senha": True},
            ],
        ),
    ]

    return criar_tela_padrao(
        titulo="Clientes",
        subtitulo="Gerencie o cadastro de clientes da biblioteca",
        placeholder_busca="Digite para buscar na lista...",
        texto_botao_novo="+ Novo Cliente",
        colunas=colunas,
        dados=dados,
        coluna_status=3,
        filtros=filtros,
        secoes_cadastro=secoes_cadastro,
        operacoes=operacoes,
        ao_buscar=buscar_clientes,
        ao_cadastrar=cadastrar_cliente,
        ao_excluir=excluir_cliente,
        ao_operar=operar_cliente,
    )
