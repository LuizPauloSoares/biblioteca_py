"""
Tela de Endereços — consulta, cadastro/edição com Regex e atualização.
Sem integração com DAO nesta etapa.
"""

from PyQt5.QtWidgets import QWidget

from front.componentes import criar_tela_padrao
from front.integracao import (
    buscar_enderecos,
    cadastrar_endereco,
    excluir_endereco,
    operar_endereco,
)
from front.validacao import campos_endereco


def criar_tela_enderecos() -> QWidget:
    """Constrói e devolve o QWidget da seção de Endereços."""
    colunas = ["ID", "Logradouro", "Bairro", "Cidade / UF", "CEP", "Status", "Ações"]
    dados = [
        ["1", "Av. Paulista, 1578",  "Bela Vista",     "São Paulo / SP",      "01310200", "ativo"],
        ["2", "Rua das Flores, 240", "Centro",         "Campinas / SP",       "13010090", "ativo"],
        ["3", "Rua Vergueiro, 3185", "Vila Mariana",   "São Paulo / SP",      "04101300", "inativo"],
        ["4", "Av. Brasil, 890",     "Jardim América", "Ribeirão Preto / SP", "14020260", "ativo"],
    ]

    filtros = ["CEP", "Logradouro", "Bairro", "Cidade", "UF", "ID do Usuário"]

    secoes_cadastro = [
        (
            "Dados do Endereço",
            [{"nome": "id_usuario", "rotulo": "ID do Usuário", "placeholder": "Ex.: 1", "regra": "id"}]
            + campos_endereco(incluir_residencia=False),
        ),
    ]

    operacoes = [
        (
            "Atualizar Endereço de Usuário",
            "Atualiza logradouro, CEP, bairro e cidade vinculados ao usuário",
            "Validar Atualização",
            [
                {"nome": "id_usuario", "rotulo": "ID do Usuário", "placeholder": "Ex.: 1",         "regra": "id"},
                {"nome": "cep",        "rotulo": "CEP",           "placeholder": "01310200",       "regra": "cep"},
                {"nome": "logradouro", "rotulo": "Logradouro",    "placeholder": "Av. Paulista",   "regra": "texto_curto"},
                {"nome": "bairro",     "rotulo": "Bairro",        "placeholder": "Bela Vista",     "regra": "texto_curto"},
                {"nome": "cidade",     "rotulo": "Cidade",        "placeholder": "São Paulo",      "regra": "texto_curto"},
            ],
        ),
    ]

    return criar_tela_padrao(
        titulo="Endereços",
        subtitulo="Consulte e gerencie endereços cadastrados",
        placeholder_busca="Digite para buscar na lista...",
        texto_botao_novo="+ Novo Endereço",
        colunas=colunas,
        dados=dados,
        coluna_status=5,
        filtros=filtros,
        secoes_cadastro=secoes_cadastro,
        operacoes=operacoes,
        ao_buscar=buscar_enderecos,
        ao_cadastrar=cadastrar_endereco,
        ao_excluir=excluir_endereco,
        ao_operar=operar_endereco,
    )
