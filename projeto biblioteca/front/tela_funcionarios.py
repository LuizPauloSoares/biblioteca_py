"""
Tela de Funcionários — consulta, cadastro com Regex e operações da equipe.
Sem integração com DAO nesta etapa.
"""

from PyQt5.QtWidgets import QWidget

from front.componentes import criar_tela_padrao
from front.integracao import (
    buscar_funcionarios,
    cadastrar_funcionario,
    excluir_funcionario,
    operar_funcionario,
)
from front.validacao import campos_dados_pessoais, campos_telefone, campos_endereco

CARGOS = ["Bibliotecário", "Atendente", "Gerente", "Administrador", "Estagiário", "Segurança"]


def criar_tela_funcionarios() -> QWidget:
    """Constrói e devolve o QWidget da seção de Funcionários."""
    colunas = ["Matrícula", "Nome", "Cargo", "E-mail", "Salário", "Ações"]
    dados = [
        ["101", "Fernanda Alves", "Bibliotecário", "fernanda@biblioteca.com", "R$ 4.200,00"],
        ["102", "Ricardo Mendes", "Atendente",     "ricardo@biblioteca.com",  "R$ 2.350,00"],
        ["103", "Patrícia Costa", "Gerente",       "patricia@biblioteca.com", "R$ 6.100,00"],
        ["104", "Lucas Martins",  "Estagiário",    "lucas@biblioteca.com",    "R$ 1.400,00"],
    ]

    filtros = ["Todos", "Matrícula", "Nome", "Cargo", "E-mail", "CPF", "Nascimento"]

    dados_profissionais = [
        {"nome": "cargo",   "rotulo": "Cargo",   "opcoes": CARGOS},
        {"nome": "salario", "rotulo": "Salário", "placeholder": "Ex.: 2500.00", "regra": "salario"},
    ]

    secoes_cadastro = [
        ("Dados Pessoais",       campos_dados_pessoais()),
        ("Dados Profissionais",  dados_profissionais),
        ("Contato Telefônico",   campos_telefone()),
        ("Endereço Residencial", campos_endereco(incluir_residencia=True)),
    ]

    operacoes = [
        (
            "Dar Aumento Salarial",
            "Soma um valor de aumento ao salário atual do funcionário",
            "Aplicar Aumento",
            [
                {"nome": "matricula", "rotulo": "Matrícula",        "placeholder": "Ex.: 101",    "regra": "id"},
                {"nome": "salario",   "rotulo": "Valor do Aumento", "placeholder": "Ex.: 450.00", "regra": "valor_positivo"},
            ],
        ),
        (
            "Promover Funcionário",
            "Atualiza cargo e salário simultaneamente",
            "Validar Promoção",
            [
                {"nome": "matricula", "rotulo": "Matrícula",    "placeholder": "Ex.: 102",     "regra": "id"},
                {"nome": "cargo",     "rotulo": "Novo Cargo",   "opcoes": CARGOS},
                {"nome": "salario",   "rotulo": "Novo Salário", "placeholder": "Ex.: 3600.00", "regra": "salario"},
            ],
        ),
        (
            "Atualizar E-mail e Senha",
            "Altera credenciais de acesso do funcionário",
            "Validar Credenciais",
            [
                {"nome": "matricula", "rotulo": "Matrícula",   "placeholder": "Ex.: 101",                "regra": "id"},
                {"nome": "email",     "rotulo": "Novo E-mail", "placeholder": "nome@gmail.com",          "regra": "email"},
                {"nome": "senha",     "rotulo": "Nova Senha",  "placeholder": "Mín. 6 chars + símbolo",  "regra": "senha", "senha": True},
            ],
        ),
    ]

    return criar_tela_padrao(
        titulo="Funcionários",
        subtitulo="Gerencie a equipe da biblioteca",
        placeholder_busca="Digite para buscar na lista...",
        texto_botao_novo="+ Novo Funcionário",
        colunas=colunas,
        dados=dados,
        filtros=filtros,
        secoes_cadastro=secoes_cadastro,
        operacoes=operacoes,
        ao_buscar=buscar_funcionarios,
        ao_cadastrar=cadastrar_funcionario,
        ao_excluir=excluir_funcionario,
        ao_operar=operar_funcionario,
    )
