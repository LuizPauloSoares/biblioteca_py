class Endereco:
    def __init__(self, uf, estado, cidade, logradouro, cep, bairro):
        self.setUf(uf)
        self.setEstado(estado)
        self.setCidade(cidade)
        self.setLogradouro(logradouro)
        self.setCep(cep)
        self.setBairro(bairro)

    def getUf(self):
        return self.__uf

    def getEstado(self):
        return self.__estado

    def getCidade(self):
        return self.__cidade

    def getLogradouro(self):
        return self.__logradouro
        
    def getCep(self):
        return self.__cep
        
    def getBairro(self):
        return self.__bairro

    def setUf(self, uf):
        uf = str(uf).strip().upper()
        if len(uf) != 2 or not uf.isalpha():
            raise ValueError("uf invalida")
        self.__uf = uf

    def setEstado(self, estado):
        self.__estado = str(estado).strip()

    def setCidade(self, cidade):
        cidade = str(cidade).strip()
        if not cidade:
            raise ValueError("cidade invalida")
        self.__cidade = cidade

    def setLogradouro(self, logradouro):
        self.__logradouro = "" if logradouro is None else str(logradouro).strip()

    def setCep(self, cep):
        cep = str(cep).strip()
        if len(cep) != 8 or not cep.isdigit():
            raise ValueError("cep invalido")
        self.__cep = cep

    def setBairro(self, bairro):
        self.__bairro = "" if bairro is None else str(bairro).strip()