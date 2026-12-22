"""
Regras de validação por expressão regular (Regex) do front-end da Biblioteca.
Espelha as regras de domínio de classes/ apenas para feedback visual imediato,
sem dependência de DAO ou banco de dados.
"""

import re

REGRAS_REGEX = {
    "id": (
        r"^\d+$",
        "Informe apenas números inteiros (ex.: 1, 102).",
    ),
    "nome": (
        r"^(?=.*[A-Za-zÀ-ÖØ-öø-ÿ])[A-Za-zÀ-ÖØ-öø-ÿ\s]{2,}$",
        "Use apenas letras e espaços (mín. 2 caracteres).",
    ),
    "cpf": (
        r"^\d{3}\.?\d{3}\.?\d{3}-?\d{2}$",
        "CPF inválido: informe 11 dígitos (ex.: 123.456.789-00).",
    ),
    "email": (
        r"^[\w.+-]+@(gmail|hotmail|outlook|yahoo|icloud)\.com(\.br)?$",
        "E-mail inválido (provedores aceitos: gmail, hotmail, outlook, yahoo, icloud).",
    ),
    "senha": (
        r"^(?=.*\d)(?=.*[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]).{6,}$",
        "Mín. 6 caracteres, com pelo menos 1 número e 1 caractere especial.",
    ),
    "data_nascimento": (
        r"^(0[1-9]|[12]\d|3[01])/(0[1-9]|1[0-2])/\d{4}$",
        "Data inválida: use o formato dd/mm/aaaa (ex.: 15/08/1998).",
    ),
    "numero_residencia": (
        r"^[A-Za-z0-9\s]{1,20}$",
        "Use apenas letras e números, sem pontuação (ex.: 120A).",
    ),
    "complemento": (
        r"^[A-Za-zÀ-ÖØ-öø-ÿ0-9\s]{0,50}$",
        "Complemento sem caracteres especiais.",
    ),
    "salario": (
        r"^\d+([.,]\d{1,2})?$",
        "Salário inválido: informe valor a partir de 900.00.",
    ),
    "valor_positivo": (
        r"^\d+([.,]\d{1,2})?$",
        "Valor inválido: informe um número positivo maior que zero.",
    ),
    "titulo": (
        r"^\S.*$",
        "O título do livro não pode ficar em branco.",
    ),
    "autor": (
        r"^(?=.*[A-Za-zÀ-ÖØ-öø-ÿ])[^0-9@#$%]{2,}$",
        "Nome do autor sem números ou símbolos (@ # $ %).",
    ),
    "editora": (
        r"^(?=.*[A-Za-zÀ-ÖØ-öø-ÿ0-9])[A-Za-zÀ-ÖØ-öø-ÿ0-9\s]{2,}$",
        "Nome da editora sem pontuação.",
    ),
    "genero": (
        r"^(?=.*[A-Za-zÀ-ÖØ-öø-ÿ])[A-Za-zÀ-ÖØ-öø-ÿ\s]{2,}$",
        "Gênero inválido: use apenas letras e espaços.",
    ),
    "ano": (
        r"^-?\d{1,4}$",
        "Ano inválido (ex.: 1899, 2024).",
    ),
    "quantidade": (
        r"^[1-9]\d*$",
        "Informe um número inteiro maior que zero.",
    ),
    "cep": (
        r"^\d{8}$",
        "CEP inválido: informe 8 dígitos sem hífen (ex.: 01310200).",
    ),
    "uf": (
        r"^[A-Za-z]{2}$",
        "UF inválida: informe 2 letras (ex.: SP).",
    ),
    "texto_curto": (
        r"^\S.{1,}$",
        "Informe pelo menos 2 caracteres.",
    ),
    "telefone": (
        r"^(\(?\d{2}\)?\s?)?\d{4,5}-?\d{4}$",
        "Telefone inválido: informe DDD + 8 ou 9 dígitos (ex.: (11) 98765-4321).",
    ),
}

MAPA_FILTRO_REGEX = {
    "id":            "id",
    "id do usuário": "id",
    "matrícula":     "id",
    "nome":          "nome",
    "e-mail":        "email",
    "cpf":           "cpf",
    "nascimento":    "data_nascimento",
    "título":        "titulo",
    "autor":         "autor",
    "editora":       "editora",
    "gênero":        "genero",
    "ano":           "ano",
    "cep":           "cep",
    "uf":            "uf",
    "número":        "telefone",
    "cargo":         "texto_curto",
    "bairro":        "texto_curto",
    "logradouro":    "texto_curto",
    "cidade":        "texto_curto",
    "tipo":          "texto_curto",
    "status":        "texto_curto",
}

# Padrões permissivos durante a digitação para QRegularExpressionValidator
# (bloqueiam caracteres inválidos sem impedir o usuário de digitar passo a passo)
VALIDADORES_DIGITACAO = {
    "id":                r"^\d*$",
    "nome":              r"^[A-Za-zÀ-ÖØ-öø-ÿ\s]*$",
    "cpf":               r"^[\d.\-]*$",
    "data_nascimento":   r"^[\d/]*$",
    "numero_residencia": r"^[A-Za-z0-9\s]*$",
    "complemento":       r"^[A-Za-zÀ-ÖØ-öø-ÿ0-9\s]*$",
    "salario":           r"^\d*([.,]\d{0,2})?$",
    "valor_positivo":    r"^\d*([.,]\d{0,2})?$",
    "autor":             r"^[^0-9@#$%]*$",
    "editora":           r"^[A-Za-zÀ-ÖØ-öø-ÿ0-9\s]*$",
    "genero":            r"^[A-Za-zÀ-ÖØ-öø-ÿ\s]*$",
    "ano":               r"^-?\d{0,4}$",
    "quantidade":        r"^([1-9]\d*)?$",
    "cep":               r"^\d*$",
    "uf":                r"^[A-Za-z]{0,2}$",
    "telefone":          r"^[\d()\-\s]*$",
}

LIMITES_CAMPO = {
    "cpf": 14,
    "cep": 8,
    "data_nascimento": 10,
    "uf": 2,
    "ano": 5,
    "telefone": 15,
    "numero_residencia": 20,
    "complemento": 50,
}


def validar_valor_regex(regra: str, texto: str, obrigatorio: bool = True) -> tuple:
    """Valida um valor contra a regra Regex informada. Retorna (valido, mensagem)."""
    valor = texto.strip()
    if not valor:
        if obrigatorio:
            return False, "Campo obrigatório."
        return True, "Opcional."

    if regra not in REGRAS_REGEX:
        return True, "Formato livre."

    padrao, msg_erro = REGRAS_REGEX[regra]
    if not re.fullmatch(padrao, valor):
        return False, msg_erro

    if regra == "salario":
        numero = float(valor.replace(",", "."))
        if numero < 900.0:
            return False, "Salário mínimo permitido é R$ 900,00."
    elif regra == "valor_positivo":
        numero = float(valor.replace(",", "."))
        if numero <= 0:
            return False, "Informe um valor maior que zero."

    return True, "✓ Formato válido"


def campos_dados_pessoais() -> list:
    """Campos padrão de usuário (Cliente e Funcionário) com suas regras Regex."""
    return [
        {"nome": "nome",            "rotulo": "Nome Completo",      "placeholder": "Ex.: Maria Souza",          "regra": "nome"},
        {"nome": "cpf",             "rotulo": "CPF",                "placeholder": "000.000.000-00",            "regra": "cpf"},
        {"nome": "email",           "rotulo": "E-mail",             "placeholder": "nome@gmail.com",            "regra": "email"},
        {"nome": "senha",           "rotulo": "Senha",              "placeholder": "Mín. 6 caracteres, 1 nº e símbolo", "regra": "senha", "senha": True},
        {"nome": "data_nascimento", "rotulo": "Data de Nascimento", "placeholder": "dd/mm/aaaa",                "regra": "data_nascimento"},
    ]


def campos_telefone(incluir_id_usuario: bool = False) -> list:
    """Campos padrão de telefone com opções e validação Regex."""
    campos = []
    if incluir_id_usuario:
        campos.append({"nome": "id_usuario", "rotulo": "ID do Usuário", "placeholder": "Ex.: 1", "regra": "id"})
    campos.extend([
        {"nome": "tipo",     "rotulo": "Tipo de Telefone", "opcoes": ["Celular", "Fixo", "Comercial", "Recado"]},
        {"nome": "telefone", "rotulo": "Número",           "placeholder": "(11) 98765-4321", "regra": "telefone"},
    ])
    return campos


def campos_endereco(incluir_residencia: bool = True) -> list:
    """Campos padrão de endereço com validação Regex."""
    campos = [
        {"nome": "cep",        "rotulo": "CEP",        "placeholder": "01310200",          "regra": "cep", "botao_cep": True},
        {"nome": "uf",         "rotulo": "UF",         "placeholder": "SP",                "regra": "uf"},
        {"nome": "cidade",     "rotulo": "Cidade",     "placeholder": "São Paulo",         "regra": "texto_curto"},
        {"nome": "bairro",     "rotulo": "Bairro",     "placeholder": "Bela Vista",        "regra": "texto_curto"},
        {"nome": "logradouro", "rotulo": "Logradouro", "placeholder": "Av. Paulista",      "regra": "texto_curto"},
    ]
    if incluir_residencia:
        campos.extend([
            {"nome": "numero_residencia", "rotulo": "Número",      "placeholder": "1578",       "regra": "numero_residencia"},
            {"nome": "complemento",       "rotulo": "Complemento", "placeholder": "Apto 42",    "regra": "complemento", "obrigatorio": False},
        ])
    return campos
