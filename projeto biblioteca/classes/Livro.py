import string
from datetime import datetime


class Livro:
    def __init__(self, autor, titulo, ano_lancamento, editora, genero, qnt_livro):
        self.setAutor(autor)
        self.setTitulo (titulo)
        self.setAno_lancamento ( ano_lancamento)
        self.setEditora (editora  )
        self.setGenero (genero    )
        self.setQnt_livro (qnt_livro)

    # geters
    def getAutor(self):
        return self.__autor

    def getTitulo(self):
        return self.__titulo

    def getAno_lancamento(self):
        return self.__ano_lancamento

    def getEditora(self):        
        return self.__editora

    def getGenero(self):         
        return self.__genero

    def getQnt_livro(self):
        return self.__qnt_livro

    # seters
    def setAutor(self, autor):
        autor = str(autor).strip()
        pontuacao = ["@", "#", "$", "%"]
        tem_pontuacao = any(char in pontuacao for char in autor)
        tem_numero = any(i in string.digits  for i in autor)
        if not autor or tem_numero or tem_pontuacao:
            raise ValueError ("nome de autor invalido")
        else:
            self.__autor = autor
        

    def setTitulo(self, titulo):
        titulo = titulo.strip()
        if titulo == "" or not titulo:
            raise ValueError("titulo invalido")
        self.__titulo = titulo

    def setAno_lancamento(self, ano_lancamento):
        try:
            ano = int(ano_lancamento)
        except (TypeError, ValueError):
            raise ValueError("ano de lançamento invalido")
        ano_atual = datetime.now().year
        if (ano > 9999 or ano < -3000) or (ano > ano_atual):
            raise ValueError ("ano de lançamento invalido")
        else:
            self.__ano_lancamento = ano

    def setEditora(self, editora): 
        tem_pontuacao = any(char in string.punctuation for char in editora)   
        if tem_pontuacao:
            raise ValueError ("nome de editora invalido")
        self.__editora = editora

    def setGenero(self, genero):  
        tem_pontuacao = any(char in string.punctuation for char in genero)
        tem_numero = any(i in string.digits  for i in genero)
        if tem_numero or tem_pontuacao:
            raise ValueError ("genero invalido")    
        self.__genero = genero

    def setQnt_livro(self, qnt_livro):
        if int(qnt_livro) <= 0:
            raise ValueError("quantidade invalida")
        self.__qnt_livro = qnt_livro