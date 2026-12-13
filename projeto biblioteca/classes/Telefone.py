class Telefone:
    def __init__(self, tipo, telefone):
        self.setTipo(tipo)
        self.setTelefone(telefone)

    def getTipo(self):
        return self.__tipo
    
    def getTelefone(self):
        return self.__telefone

    def setTipo(self, tipo):
        lista_tipos = ["Celular","Fixo","Comercial","Recado"]
        tem_tipo = any(i == tipo for i in lista_tipos)
        if tem_tipo:
            self.__tipo = tipo   
        else:
            raise ValueError ("tipo de telefone invalido")

    def setTelefone(self, telefone):
        tel_limpo = (
            str(telefone)
            .replace("(", "")
            .replace(")", "")
            .replace("-", "")
            .replace(" ", "")
            .strip()
        )
        if not tel_limpo.isdigit():
            raise ValueError("deve conter apenas numeros")
        if self.getTipo() == "Fixo" and len(tel_limpo) != 10:
            raise ValueError ("telefone fixo deve ter 10 digitos")
        if self.getTipo() != "Fixo" and len(tel_limpo) != 11:
            raise ValueError ("telefone  deve ter 11 digitos")
        self.__telefone = tel_limpo