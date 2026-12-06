# CRUD Simples em Python com SQLite3

Módulo utilitário em Python que fornece funções básicas de **CRUD** (*Create, Read, Update, Delete*) para bancos de dados **SQLite3**, utilizando consultas parametrizadas para segurança, controle de transações (`commit` e `rollback`) e fechamento automático de conexões.

---

## 📋 Pré-requisitos

* **Python 3.x**
* Biblioteca padrão `sqlite3` (já inclusa na instalação padrão do Python).

---

## ⚙️ Configuração

1. Salve o código em um arquivo Python (ex: `database.py`).
2. Altere a variável `db_filename` no início do arquivo para o caminho/nome do seu arquivo de banco de dados:

```python
db_filename = "meu_banco.db"
```

> **Nota sobre MySQL:** Caso deseje adaptar este código para MySQL, substitua os placeholders `?` nas queries SQL por `%s` e utilize o conector correspondente (como `mysql-connector-python`).

---

## ⚠️ Convenção de Nomenclatura de Tabelas

As funções `select`, `update` e `delete` assumem que a chave primária (ID) de cada tabela segue o padrão `id<NomeDaTabela>`.

* Exemplo: Para a tabela `Cliente`, a coluna de ID esperada é `idCliente`.

---

## 🚀 Funções Disponíveis

### 1. Inserir registros (`insert`)
Adiciona uma nova linha na tabela especificada.

* **Assinatura:** `insert(tabela: str, colunas: tuple, values: tuple)`
* **Exemplo de uso:**
```python
insert("Cliente", ("nome", "sobrenome"), ("João", "Silva"))
```

### 2. Buscar um registro por ID (`select`)
Retorna um único registro correspondente ao ID informado.

* **Assinatura:** `select(tabela: str, colunas: str, id: int)`
* **Exemplo de uso:**
```python
select("Cliente", "idCliente, nome, sobrenome, cpf, telefone", 1)
```

### 3. Listar todos os registros (`list_all`)
Retorna todos os registros da tabela.

* **Assinatura:** `list_all(tabela: str, colunas: str)`
* **Exemplos de uso:**
```python
# Buscar todas as colunas
list_all("Cliente", "*")

# Buscar colunas específicas
list_all("Cliente", "nome, sobrenome")
```

### 4. Atualizar um registro (`update`)
Atualiza os dados de um registro existente com base no seu ID.

* **Assinatura:** `update(tabela: str, colunas: tuple, values: tuple, id: int)`
* **Exemplo de uso:**
```python
update("Cliente", ("nome", "sobrenome"), ("Enzo", "Silva"), 2)
```

### 5. Deletar um registro (`delete`)
Remove permanentemente um registro da tabela com base no seu ID.

* **Assinatura:** `delete(tabela: str, id: int)`
* **Exemplo de uso:**
```python
delete("Cliente", 4)
```

---

## 🔒 Segurança e Boas Práticas

* **Consultas Parametrizadas:** Todas as operações que recebem valores (`insert`, `select`, `update` e `delete`) utilizam placeholders (`?`), prevenindo falhas de sintaxe com caracteres especiais e ataques de *SQL Injection*.
* **Integridade de Dados:** Em caso de falha durante a execução de uma query, a operação é revertida automaticamente com `conn.rollback()`.
* **Gerenciamento de Conexão:** O bloco `finally` garante que a conexão com o banco seja sempre encerrada (`conn.close()`), mesmo quando ocorrem erros.
