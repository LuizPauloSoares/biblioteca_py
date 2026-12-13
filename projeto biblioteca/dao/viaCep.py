import requests
from classes.Endereco import Endereco


def verCep(cep):
    cep_limpo = str(cep).replace("-", "").strip()
    if len(cep_limpo) != 8 or not cep_limpo.isdigit():
        print("cep invalido")
        return None

    url = f"https://viacep.com.br/ws/{cep_limpo}/json/"

    try:
        pergunta = requests.get(url, timeout=10)

        if pergunta.status_code == 200:
            resposta = pergunta.json()

            if resposta.get("erro") in (True, "true"):
                print("cep nao encontrado")
                return None

            logradouro = resposta.get("logradouro", "")
            bairro = resposta.get("bairro", "")
            cidade = resposta.get("localidade", "")
            uf = resposta.get("uf", "")
            estado = resposta.get("estado", "")

            print("cep encontrado")
            endereco = Endereco(uf, estado, cidade, logradouro, cep_limpo, bairro)
            return endereco

        print("cep nao encontrado")
        return None

    except Exception as e:
        print(f"erro ao consultar cep: {e}")
        return None


def resolver_endereco(endereco_ou_cep):
    """Aceita um CEP (str) ou Endereco; completa via ViaCEP quando necessário."""
    if isinstance(endereco_ou_cep, str):
        return verCep(endereco_ou_cep)

    if isinstance(endereco_ou_cep, Endereco):
        campos_vazios = (
            not endereco_ou_cep.getUf()
            or not endereco_ou_cep.getCidade()
            or not endereco_ou_cep.getLogradouro()
            or not endereco_ou_cep.getBairro()
        )
        if campos_vazios:
            return verCep(endereco_ou_cep.getCep())
        return endereco_ou_cep

    return None
