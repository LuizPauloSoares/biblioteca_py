"""
Camada de integração entre as telas do front-end e as DAOs do projeto.
Faz importação tardia das DAOs para evitar erro de conexão na abertura da janela
(devido à chamada direta no final de conexao/Conexao.py) e converte resultados
do pyodbc para o formato esperado pela QTableWidget.
"""

from datetime import datetime

from classes.Cliente import Cliente
from classes.Endereco import Endereco
from classes.Funcionario import Funcionario
from classes.Livro import Livro
from classes.Telefone import Telefone

ESTADOS_POR_UF = {
    "AC": "Acre", "AL": "Alagoas", "AP": "Amapá", "AM": "Amazonas",
    "BA": "Bahia", "CE": "Ceará", "DF": "Distrito Federal", "ES": "Espírito Santo",
    "GO": "Goiás", "MA": "Maranhão", "MT": "Mato Grosso", "MS": "Mato Grosso do Sul",
    "MG": "Minas Gerais", "PA": "Pará", "PB": "Paraíba", "PR": "Paraná",
    "PE": "Pernambuco", "PI": "Piauí", "RJ": "Rio de Janeiro", "RN": "Rio Grande do Norte",
    "RS": "Rio Grande do Sul", "RO": "Rondônia", "RR": "Roraima", "SC": "Santa Catarina",
    "SP": "São Paulo", "SE": "Sergipe", "TO": "Tocantins",
}


def limpar_numeros(valor: str) -> str:
    """Remove pontuação comum (., -, (), espaços) de CPF, CEP ou telefone."""
    return (
        str(valor)
        .replace(".", "")
        .replace("-", "")
        .replace("(", "")
        .replace(")", "")
        .replace(" ", "")
        .strip()
    )


def converter_data_sql(data_str: str) -> str:
    """Converte dd/mm/aaaa para yyyy-mm-dd aceito pelo SQL Server."""
    return datetime.strptime(data_str.strip(), "%d/%m/%Y").strftime("%Y-%m-%d")


def formatar_moeda(valor) -> str:
    """Formata valor numérico como moeda brasileira (ex.: R$ 2.350,00)."""
    texto = f"{float(valor):,.2f}"
    return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")


def normalizar_linhas_dao(resultado) -> list:
    """Garante retorno em lista (cobre None, fetchone e fetchall)."""
    if not resultado:
        return []
    if isinstance(resultado, list):
        return resultado
    return [resultado]


def _montar_telefone_e_endereco(valores: dict) -> tuple:
    """Instancia Telefone e Endereco a partir do dicionário de campos do formulário."""
    uf = valores["uf"].strip().upper()
    estado = ESTADOS_POR_UF.get(uf, uf)
    telefone = Telefone(valores["tipo"], valores["telefone"])
    endereco = Endereco(
        uf,
        estado,
        valores["cidade"],
        valores["logradouro"],
        valores["cep"],
        valores["bairro"],
    )
    return telefone, endereco


def _executar_busca(fn_consulta, fn_formatar):
    """Executa consulta DAO com tratamento seguro de conexão e normalização de linhas."""
    try:
        bruto = fn_consulta()
        linhas = [fn_formatar(r) for r in normalizar_linhas_dao(bruto)]
        return True, linhas, ""
    except Exception as exc:
        return False, [], f"Erro ao consultar banco: {exc}"


def _executar_escrita(fn_acao, msg_sucesso_padrao: str):
    """Executa operação de escrita na DAO e converte retorno em (sucesso, mensagem)."""
    try:
        retorno = fn_acao()
        if retorno is None:
            return False, "Operação não concluída pelo banco (verifique os dados ou a conexão)."
        return True, str(retorno) if isinstance(retorno, str) else msg_sucesso_padrao
    except ValueError as exc:
        return False, f"Dados inválidos: {exc}"
    except Exception as exc:
        return False, f"Erro ao comunicar com o banco: {exc}"


# ══════════════════════════════════════════════════════
# CLIENTES
# ══════════════════════════════════════════════════════
def buscar_clientes(criterio: str, termo: str) -> tuple:
    def consultar():
        from dao.ClienteDao import ClienteDAO

        texto = termo.strip()
        if criterio == "Todos" or not texto:
            return ClienteDAO.buscar_todos()
        mapa = {
            "Nome":       ClienteDAO.buscar_por_nome,
            "E-mail":     ClienteDAO.buscar_por_email,
            "CPF":        lambda v: ClienteDAO.buscar_por_cpf(limpar_numeros(v)),
            "Nascimento": lambda v: ClienteDAO.buscar_por_data_nascimento(converter_data_sql(v)),
        }
        fn = mapa.get(criterio)
        return fn(texto) if fn else ClienteDAO.buscar_todos()

    return _executar_busca(
        consultar,
        lambda r: [str(r[0]), str(r[1]), str(r[3]), str(r[6])],
    )


def cadastrar_cliente(valores: dict) -> tuple:
    def salvar():
        from dao.ClienteDao import ClienteDAO

        cliente = Cliente(
            valores["nome"],
            valores["cpf"],
            valores["email"],
            valores["senha"],
            valores["data_nascimento"],
            valores["numero_residencia"],
            valores.get("complemento", ""),
        )
        telefone, endereco = _montar_telefone_e_endereco(valores)
        return ClienteDAO.cadastro_cliente(cliente, telefone, endereco)

    return _executar_escrita(salvar, "Cliente cadastrado com sucesso!")


def excluir_cliente(id_registro: str, _linha: list) -> tuple:
    def remover():
        from dao.ClienteDao import ClienteDAO

        return ClienteDAO.excluir_cliente(int(id_registro))

    return _executar_escrita(remover, "Cliente excluído com sucesso!")


def operar_cliente(titulo_op: str, valores: dict) -> tuple:
    def executar():
        from dao.ClienteDao import ClienteDAO

        id_cli = int(valores["id_cliente"])
        if titulo_op == "Atualizar Status do Cliente":
            return ClienteDAO.atualizar_status(id_cli, valores["status"])
        if titulo_op == "Atualizar E-mail e Senha":
            return ClienteDAO.atualizar_email_senha(id_cli, valores["email"], valores["senha"])
        if titulo_op == "Redefinir Apenas a Senha":
            return ClienteDAO.atualizar_senha(id_cli, valores["senha"])
        return None

    return _executar_escrita(executar, "Operação realizada com sucesso!")


# ══════════════════════════════════════════════════════
# FUNCIONÁRIOS
# ══════════════════════════════════════════════════════
def buscar_funcionarios(criterio: str, termo: str) -> tuple:
    def consultar():
        from dao.FuncionarioDao import FuncionarioDAO

        texto = termo.strip()
        if criterio == "Todos" or not texto:
            return FuncionarioDAO.buscar_funcionarios()
        mapa = {
            "Matrícula":  lambda v: FuncionarioDAO.buscar_funcionario(int(v)),
            "Nome":       FuncionarioDAO.buscar_por_nome,
            "Cargo":      FuncionarioDAO.buscar_por_cargo,
            "E-mail":     FuncionarioDAO.buscar_por_email,
            "CPF":        lambda v: FuncionarioDAO.buscar_por_cpf(limpar_numeros(v)),
            "Nascimento": lambda v: FuncionarioDAO.buscar_por_data_nascimento(converter_data_sql(v)),
        }
        fn = mapa.get(criterio)
        return fn(texto) if fn else FuncionarioDAO.buscar_funcionarios()

    def formatar(r):
        salario = formatar_moeda(r[6]) if len(r) > 6 and r[6] is not None else "—"
        return [str(r[4]), str(r[0]), str(r[5]), str(r[2]), salario]

    return _executar_busca(consultar, formatar)


def cadastrar_funcionario(valores: dict) -> tuple:
    def salvar():
        from dao.FuncionarioDao import FuncionarioDAO

        salario = float(valores["salario"].replace(",", "."))
        func = Funcionario(
            valores["nome"],
            valores["cpf"],
            valores["email"],
            valores["senha"],
            valores["data_nascimento"],
            valores["numero_residencia"],
            valores.get("complemento", ""),
            salario,
            valores["cargo"],
        )
        telefone, endereco = _montar_telefone_e_endereco(valores)
        return FuncionarioDAO.cadastroFuncionario(func, telefone, endereco)

    return _executar_escrita(salvar, "Funcionário cadastrado com sucesso!")


def excluir_funcionario(id_registro: str, _linha: list) -> tuple:
    def remover():
        from dao.FuncionarioDao import FuncionarioDAO

        return FuncionarioDAO.excluir_funcionario(int(id_registro))

    return _executar_escrita(remover, "Funcionário excluído com sucesso!")


def operar_funcionario(titulo_op: str, valores: dict) -> tuple:
    def executar():
        from dao.FuncionarioDao import FuncionarioDAO

        matricula = int(valores["matricula"])
        if titulo_op == "Dar Aumento Salarial":
            return FuncionarioDAO.aumento(matricula, float(valores["salario"].replace(",", ".")))
        if titulo_op == "Promover Funcionário":
            return FuncionarioDAO.promocao(
                matricula,
                float(valores["salario"].replace(",", ".")),
                valores["cargo"],
            )
        if titulo_op == "Atualizar E-mail e Senha":
            return FuncionarioDAO.atualizar_email(matricula, valores["email"], valores["senha"])
        return None

    return _executar_escrita(executar, "Operação realizada com sucesso!")


# ══════════════════════════════════════════════════════
# LIVROS
# ══════════════════════════════════════════════════════
def buscar_livros(criterio: str, termo: str) -> tuple:
    def consultar():
        from dao.LivroDao import LivroDAO

        texto = termo.strip()
        if criterio == "Todos" or not texto:
            return LivroDAO.selecionar_todos()
        mapa = {
            "Título":  LivroDAO.verificar_livro,
            "ID":      lambda v: LivroDAO.verificar_id(int(v)),
            "Autor":   LivroDAO.pesquisar_autor,
            "Editora": LivroDAO.pesquisar_editora,
            "Gênero":  LivroDAO.pesquisar_genero,
            "Ano":     lambda v: LivroDAO.pesquisar_ano(int(v)),
        }
        fn = mapa.get(criterio)
        return fn(texto) if fn else LivroDAO.selecionar_todos()

    def formatar(r):
        status = "disponível" if int(r[6]) > 0 else "esgotado"
        return [str(r[0]), str(r[1]), str(r[2]), str(r[5]), str(r[3]), str(r[6]), status]

    return _executar_busca(consultar, formatar)


def cadastrar_livro(valores: dict) -> tuple:
    def salvar():
        from dao.LivroDao import LivroDAO

        livro = Livro(
            valores["autor"],
            valores["titulo"],
            int(valores["ano_lancamento"]),
            valores["editora"],
            valores["genero"],
            int(valores["qnt_livro"]),
        )
        return LivroDAO.cadastro_livro(livro)

    return _executar_escrita(salvar, "Livro cadastrado com sucesso!")


def excluir_livro(id_registro: str, _linha: list) -> tuple:
    def remover():
        from dao.LivroDao import LivroDAO

        return LivroDAO.excluir_livro(int(id_registro))

    return _executar_escrita(remover, "Livro excluído com sucesso!")


def operar_livro(titulo_op: str, valores: dict) -> tuple:
    def executar():
        from dao.LivroDao import LivroDAO

        id_livro = int(valores["id_livro"])
        if titulo_op == "Emprestar Livro":
            return LivroDAO.emprestar_livro(
                id_livro,
                int(valores["id_cliente"]),
                int(valores["id_funcionario"]),
            )
        if titulo_op == "Devolver Livro":
            return LivroDAO.devolver_livro(id_livro, int(valores["id_cliente"]))
        if titulo_op == "Atualizar Quantidade em Estoque":
            return LivroDAO.atualizarQnt(id_livro, int(valores["qnt"]))
        return None

    return _executar_escrita(executar, "Operação realizada com sucesso!")


# ══════════════════════════════════════════════════════
# ENDEREÇOS
# ══════════════════════════════════════════════════════
def buscar_enderecos(criterio: str, termo: str) -> tuple:
    texto = termo.strip()
    if not texto:
        return True, [], ""

    def consultar():
        from dao.ennderecoDao import EnderecoDAO

        mapa = {
            "CEP":           lambda v: EnderecoDAO.verificar_cep(limpar_numeros(v)),
            "Logradouro":    EnderecoDAO.verificar_logradouro,
            "Bairro":        EnderecoDAO.verificar_bairro,
            "Cidade":        EnderecoDAO.verificar_cidade,
            "UF":            lambda v: EnderecoDAO.verificar_uf(v.upper()),
            "ID do Usuário": lambda v: EnderecoDAO.listar_endereco_usuario(int(v)),
        }
        fn = mapa.get(criterio)
        return fn(texto) if fn else None

    def formatar(r):
        if criterio == "ID do Usuário":
            return [str(r[0]), str(r[4]), str(r[6]), f"{r[8]} / {r[9]}", str(r[5]).strip(), str(r[7]).lower()]
        return [str(r[0]), str(r[1]), str(r[3]), f"{r[5]} / {r[6]}", str(r[2]).strip(), str(r[4]).lower()]

    return _executar_busca(consultar, formatar)


def cadastrar_endereco(valores: dict) -> tuple:
    def salvar():
        from dao.ennderecoDao import EnderecoDAO

        return EnderecoDAO.atualizar_endereco(
            int(valores["id_usuario"]),
            valores["logradouro"].strip(),
            limpar_numeros(valores["cep"]),
            valores["bairro"].strip(),
            valores["cidade"].strip(),
        )

    return _executar_escrita(salvar, "Endereço vinculado ao usuário com sucesso!")


def excluir_endereco(id_registro: str, _linha: list) -> tuple:
    def remover():
        from dao.ennderecoDao import EnderecoDAO

        return EnderecoDAO.excluir_endereco(int(id_registro))

    return _executar_escrita(remover, "Endereço excluído com sucesso!")


def operar_endereco(titulo_op: str, valores: dict) -> tuple:
    def executar():
        from dao.ennderecoDao import EnderecoDAO

        if titulo_op == "Atualizar Endereço de Usuário":
            return EnderecoDAO.atualizar_endereco(
                int(valores["id_usuario"]),
                valores["logradouro"].strip(),
                limpar_numeros(valores["cep"]),
                valores["bairro"].strip(),
                valores["cidade"].strip(),
            )
        return None

    return _executar_escrita(executar, "Endereço atualizado com sucesso!")


# ══════════════════════════════════════════════════════
# TELEFONES
# ══════════════════════════════════════════════════════
def buscar_telefones(criterio: str, termo: str) -> tuple:
    texto = termo.strip()
    if not texto:
        return True, [], ""

    def consultar():
        from dao.TelefoneDao import TelefoneDAO

        mapa = {
            "Número": lambda v: TelefoneDAO.buscar_por_numero(limpar_numeros(v)),
            "Nome":   TelefoneDAO.buscar_por_nome,
            "Tipo":   TelefoneDAO.buscar_por_tipo,
            "Status": lambda v: TelefoneDAO.buscar_por_status(v.upper()),
        }
        fn = mapa.get(criterio)
        return fn(texto) if fn else None

    return _executar_busca(
        consultar,
        lambda r: [str(r[0]), str(r[1]), str(r[7]), str(r[5]).strip(), str(r[6]).lower()],
    )


def cadastrar_telefone(valores: dict) -> tuple:
    def salvar():
        from dao.TelefoneDao import TelefoneDAO

        return TelefoneDAO.cadastra_num(
            valores["tipo"],
            limpar_numeros(valores["telefone"]),
            int(valores["id_usuario"]),
        )

    return _executar_escrita(salvar, "Telefone cadastrado com sucesso!")


def excluir_telefone(id_registro: str, _linha: list) -> tuple:
    def remover():
        from dao.TelefoneDao import TelefoneDAO

        return TelefoneDAO.excluir_telefone(int(id_registro))

    return _executar_escrita(remover, "Telefone excluído com sucesso!")


def operar_telefone(titulo_op: str, valores: dict) -> tuple:
    def executar():
        from dao.TelefoneDao import TelefoneDAO

        id_tel = int(valores["id_telefone"])
        if titulo_op == "Atualizar Número e Tipo":
            return TelefoneDAO.atualizar_telefone(
                id_tel,
                limpar_numeros(valores["telefone"]),
                valores["tipo"],
            )
        if titulo_op == "Atualizar Status do Telefone":
            return TelefoneDAO.atualizar_status(id_tel, valores["status"].upper())
        return None

    return _executar_escrita(executar, "Operação realizada com sucesso!")
