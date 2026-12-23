# 📚 Library Management System

[🇧🇷 Português](README.md) | **🇺🇸 English**

A desktop application built with **Python + PyQt5 + SQL Server** to manage customers, employees, books, addresses, phone numbers and loans. The interface is in Portuguese.

## 🖼️ Screenshots

### Book search
![Book search screen](docs/screenshots/01-consulta-livros.jpeg)
Lists the collection with filters, availability status, and edit and delete actions.

### Customer registration
![Customer registration form](docs/screenshots/02-cadastro-cliente.jpeg)
Form with real-time Regex validation for personal and phone data.

### Book operations
![Loan, return and stock operations](docs/screenshots/03-operacoes-livros.jpeg)
Loans, returns and stock updates.

## ⚙️ Features

- Create, search and delete customers, employees, books and phone numbers
- Update and deactivate addresses, with automatic postal code lookup (ViaCEP)
- Record loans (7-day period) and returns
- Manage customer status, employee raises and promotions

## 🧩 How it works

`UI (front/) → integracao.py → DAOs (pyodbc) → SQL Server`

- Domain classes validate registration data
- Stored procedures hold much of the business logic
- Triggers update stock, mark loans as returned or late, and handle deletions

## 🛠️ Technologies

Python 3 · PyQt5 · SQL Server · pyodbc · requests · ViaCEP API · Regex · OOP

## 🗄️ Data structure

| Table | Contents |
|---|---|
| `tbl_uf` / `tbl_cidade` / `tbl_endereco` | State, city, address |
| `tbl_usuario` | Data shared by customers and employees |
| `tbl_cliente` / `tbl_funcionario` | User specializations |
| `tbl_telefone` | User phone numbers |
| `tbl_livro` | Book collection |
| `tbl_emprestimo` | Book + customer + employee |

```
Main.py     → entry point
front/      → screens, components, style, validation
classes/    → entities
dao/        → database access and ViaCEP
conexao/    → SQL Server connection
```

## ✅ Requirements

- Python 3.10+
- SQL Server
- `SQL Server` ODBC driver (included with Windows)

## 🚀 Installation

1. Clone the project:
   ```bash
   git clone https://github.com/LuizPauloSoares/biblioteca_py.git
   cd biblioteca_py
   ```
2. Install the dependencies:
   ```bash
   pip install PyQt5 pyodbc requests
   ```
3. In SQL Server, run `SQLQuery1.sql` (database, tables and states), then the `procedures*.sql` scripts.
   > ⚠️ The scripts contain test `EXEC` commands, including updates and deletions. Remove or skip them.
4. Set `Server` and `Database` in `conexao/Conexao.py`. Defaults: `(local)`, `bancoPython` and Windows authentication.
5. Run:
   ```bash
   python Main.py
   ```

## 💡 Usage example

1. In **Livros → Novo Cadastro**, register a book.
2. In **Livros → Operações da Seção**, enter the book ID, customer ID and employee number.
3. In **Consultar e Buscar**, check the updated quantity.

## 🚧 Status

In development. Database, DAOs and UI are integrated.

## 🗺️ Roadmap

- [ ] Hash stored passwords
- [ ] Show registration procedure errors in the UI
- [ ] Fix the ID used when changing e-mail and password
- [ ] Make "New Quantity" replace the stock (it currently adds to it)
- [ ] Add `requirements.txt` and automated tests

## 📄 License

Educational project.

## 👤 Author and credits

**Luiz Paulo Soares**: back end and database.
Front end and Regex validation developed with help from **Antigravity** (AI).

- 📧 E-mail: _add_
- 💼 LinkedIn: _add_
- 📸 Instagram: _add_
- 🐙 GitHub: [LuizPauloSoares](https://github.com/LuizPauloSoares)
