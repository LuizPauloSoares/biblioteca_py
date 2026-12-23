# 📚 Sistema de Gestão de Biblioteca

**🇧🇷 Português** | [🇺🇸 English](README.en.md)

Aplicação desktop em **Python + PyQt5 + SQL Server** para gerenciar clientes, funcionários, livros, endereços, telefones e empréstimos.

## 🖼️ Screenshots

### Consulta de livros
![Tela de consulta de livros](docs/screenshots/01-consulta-livros.jpeg)
Lista o acervo com filtro, status de disponibilidade e ações de editar e excluir.

### Cadastro de cliente
![Formulário de cadastro de cliente](docs/screenshots/02-cadastro-cliente.jpeg)
Formulário com validação Regex em tempo real para dados pessoais e telefone.

### Operações com livros
![Operações de empréstimo, devolução e estoque](docs/screenshots/03-operacoes-livros.jpeg)
Empréstimo, devolução e atualização de estoque.

## ⚙️ O que o sistema faz

- Cadastra, consulta e exclui clientes, funcionários, livros e telefones
- Atualiza e inativa endereços, com busca automática por CEP (ViaCEP)
- Registra empréstimos (prazo de 7 dias) e devoluções
- Controla status de clientes, além de aumento e promoção de funcionários

## 🧩 Como funciona

`Interface (front/) → integracao.py → DAOs (pyodbc) → SQL Server`

- As classes de domínio validam os dados de cadastro
- Stored procedures concentram boa parte das regras de negócio
- Triggers atualizam o estoque, marcam o empréstimo como `devolvido` ou `atrasado` e tratam exclusões

## 🛠️ Tecnologias

Python 3 · PyQt5 · SQL Server · pyodbc · requests · API ViaCEP · Regex · POO

## 🗄️ Estrutura de dados

| Tabela | Conteúdo |
|---|---|
| `tbl_uf` / `tbl_cidade` / `tbl_endereco` | Localização |
| `tbl_usuario` | Dados comuns de clientes e funcionários |
| `tbl_cliente` / `tbl_funcionario` | Especializações de usuário |
| `tbl_telefone` | Telefones do usuário |
| `tbl_livro` | Acervo |
| `tbl_emprestimo` | Livro + cliente + funcionário |

```
Main.py     → ponto de entrada
front/      → telas, componentes, estilo, validação
classes/    → entidades
dao/        → acesso ao banco e ViaCEP
conexao/    → conexão com o SQL Server
```

## ✅ Pré-requisitos

- Python 3.10+
- SQL Server
- Driver ODBC `SQL Server` (padrão do Windows)

## 🚀 Instalação

1. Clone o projeto:
   ```bash
   git clone https://github.com/LuizPauloSoares/biblioteca_py.git
   cd biblioteca_py
   ```
2. Instale as dependências:
   ```bash
   pip install PyQt5 pyodbc requests
   ```
3. No SQL Server, execute `SQLQuery1.sql` (banco, tabelas e UFs) e depois os scripts `procedures*.sql`.
   > ⚠️ Os scripts têm comandos `EXEC` de teste, inclusive de alteração e exclusão. Remova-os ou ignore-os ao executar.
4. Ajuste `Server` e `Database` em `conexao/Conexao.py`. O padrão é `(local)`, `bancoPython` e login do Windows.
5. Execute:
   ```bash
   python Main.py
   ```

## 💡 Exemplo de uso

1. Em **Livros → Novo Cadastro**, cadastre um livro.
2. Em **Livros → Operações da Seção**, informe o ID do livro, o ID do cliente e a matrícula do funcionário.
3. Em **Consultar e Buscar**, confira a quantidade atualizada.

## 🚧 Status

Em desenvolvimento. Banco, DAOs e interface estão integrados.

## 🗺️ Roadmap

- [ ] Armazenar senhas com hash
- [ ] Exibir na interface os erros das procedures de cadastro
- [ ] Corrigir o ID usado na troca de e-mail e senha
- [ ] Fazer "Nova Quantidade" substituir o estoque (hoje soma)
- [ ] Adicionar `requirements.txt` e testes automatizados

## 📄 Licença

Projeto de uso educacional.

## 👤 Autor e créditos

**Luiz Paulo Soares**: back-end e banco de dados.
Front-end e validações Regex desenvolvidos com apoio do **Antigravity** (IA).

- 📧 E-mail: _adicionar_
- 💼 LinkedIn: _adicionar_
- 📸 Instagram: _adicionar_
- 🐙 GitHub: [LuizPauloSoares](https://github.com/LuizPauloSoares)
