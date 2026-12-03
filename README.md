# 🎬 Banco de Dados de Streaming — PostgreSQL

Trabalho da **Aula 03**: criação de um banco de dados de streaming com uma tabela
contendo **NOME**, **DURAÇÃO (MIN)** e **NOTA (0–5)**, inserção de 20 registros,
atualização de 5 e exclusão de 5.

> **SGBD:** PostgreSQL 17.6
> **Banco:** `streaming`
> **Tabela:** `conteudos`

---

## ✅ Requisitos do trabalho

| Requisito | Status | Evidência |
|---|:---:|---|
| Criar um banco de dados de Streaming | ✅ | `CREATE DATABASE streaming;` — [print 01](prints/01_criacao_banco_tabela.png) |
| Criar tabela com NOME, DURAÇÃO (MIN) e NOTA (0–5) | ✅ | [print 01](prints/01_criacao_banco_tabela.png) |
| Inserir 20 registros | ✅ | [print 02](prints/02_insercao_20_registros.png) e [print 03](prints/03_20_registros.png) |
| Atualizar 5 dados (duração ou nota) | ✅ | [print 04](prints/04_atualizacao_5_registros.png) |
| Apagar 5 registros | ✅ | [print 05](prints/05_exclusao_5_registros.png) |
| Resultado final | ✅ | 15 registros restantes — [print 06](prints/06_resultado_final.png) |

---

## 🗂️ Estrutura do repositório

```
aula.03/
├── README.md                  ← esta documentação (comandos + prints)
├── sql/
│   ├── 01_criar_banco_e_tabela.sql
│   ├── 02_inserir_20_registros.sql
│   ├── 03_atualizar_5_registros.sql
│   ├── 04_apagar_5_registros.sql
│   ├── 05_resultado_final.sql
│   └── script_completo.sql    ← todos os comandos em sequência
├── prints/
│   ├── 01_criacao_banco_tabela.png
│   ├── 02_insercao_20_registros.png
│   ├── 03_20_registros.png
│   ├── 04_atualizacao_5_registros.png
│   ├── 05_exclusao_5_registros.png
│   ├── 06_resultado_final.png
│   └── fontes/                ← saída real do psql usada para gerar os prints
├── dump/
│   └── streaming_dump.sql     ← backup do banco (pg_dump)
└── scripts/                   ← scripts usados para executar e gerar os prints
```

---

## 🧱 Modelagem da tabela

```mermaid
erDiagram
    CONTEUDOS {
        varchar nome PK "Nome do filme/série"
        integer duracao_min "Duração em minutos"
        numeric nota "Nota de 0 a 5"
    }
```

| Coluna | Tipo | Regra |
|---|---|---|
| `nome` | `VARCHAR(150)` | Chave primária, obrigatório |
| `duracao_min` | `INTEGER` | Obrigatório e maior que 0 |
| `nota` | `NUMERIC(2,1)` | Obrigatório, entre 0 e 5 |

---

## 1️⃣ Criar o banco e a tabela

```sql
-- Criar o banco (conectado ao banco "postgres")
CREATE DATABASE streaming;

-- Conectar ao banco criado
\c streaming

-- Criar a tabela
CREATE TABLE conteudos (
    nome        VARCHAR(150) PRIMARY KEY,
    duracao_min INTEGER      NOT NULL CHECK (duracao_min > 0),
    nota        NUMERIC(2,1) NOT NULL CHECK (nota >= 0 AND nota <= 5)
);

-- Conferir a estrutura
\d conteudos
```

![Print 01 - Criação do banco e da tabela](prints/01_criacao_banco_tabela.png)

---

## 2️⃣ Inserir 20 registros

```sql
INSERT INTO conteudos (nome, duracao_min, nota) VALUES
    ('Breaking Bad',        47, 4.9),
    ('Stranger Things',     51, 4.7),
    ('The Crown',           58, 4.5),
    ('Dark',                53, 4.6),
    ('Black Mirror',        61, 4.4),
    ('The Mandalorian',     42, 4.1),
    ('Wednesday',           49, 4.3),
    ('The Boys',            62, 4.5),
    ('Peaky Blinders',      57, 4.8),
    ('La Casa de Papel',    50, 4.0),
    ('Round 6',             54, 4.2),
    ('The Witcher',         60, 3.9),
    ('Bridgerton',          55, 4.0),
    ('Narcos',              52, 4.6),
    ('Ozark',               56, 4.4),
    ('Succession',          60, 4.7),
    ('The Last of Us',      53, 4.8),
    ('Loki',                45, 4.0),
    ('The Umbrella Academy',48, 3.8),
    ('Sex Education',       50, 4.1);

-- Conferir a quantidade
SELECT COUNT(*) AS total_registros FROM conteudos;
```

![Print 02 - Inserção dos 20 registros](prints/02_insercao_20_registros.png)

### Conferência dos 20 registros

```sql
SELECT nome, duracao_min, nota
FROM conteudos
ORDER BY nota DESC, nome;
```

![Print 03 - Tabela com os 20 registros](prints/03_20_registros.png)

---

## 3️⃣ Atualizar 5 registros

Foram alteradas a **duração** e/ou a **nota** de 5 registros:

```sql
-- 1) The Witcher: nota 3.9 -> 4.2
UPDATE conteudos
SET nota = 4.2
WHERE nome = 'The Witcher';

-- 2) La Casa de Papel: nota 4.0 -> 4.3
UPDATE conteudos
SET nota = 4.3
WHERE nome = 'La Casa de Papel';

-- 3) The Umbrella Academy: duração 48 -> 50 e nota 3.8 -> 4.0
UPDATE conteudos
SET duracao_min = 50,
    nota = 4.0
WHERE nome = 'The Umbrella Academy';

-- 4) Wednesday: duração 49 -> 52
UPDATE conteudos
SET duracao_min = 52
WHERE nome = 'Wednesday';

-- 5) Black Mirror: nota 4.4 -> 4.6
UPDATE conteudos
SET nota = 4.6
WHERE nome = 'Black Mirror';

-- Conferir os registros atualizados
SELECT nome, duracao_min, nota
FROM conteudos
WHERE nome IN (
    'The Witcher',
    'La Casa de Papel',
    'The Umbrella Academy',
    'Wednesday',
    'Black Mirror'
)
ORDER BY nome;
```

![Print 04 - Atualização de 5 registros](prints/04_atualizacao_5_registros.png)

---

## 4️⃣ Apagar 5 registros

```sql
DELETE FROM conteudos WHERE nome = 'Sex Education';
DELETE FROM conteudos WHERE nome = 'Loki';
DELETE FROM conteudos WHERE nome = 'Bridgerton';
DELETE FROM conteudos WHERE nome = 'The Umbrella Academy';
DELETE FROM conteudos WHERE nome = 'La Casa de Papel';

-- Conferir a quantidade restante (20 - 5 = 15)
SELECT COUNT(*) AS total_registros FROM conteudos;
```

![Print 05 - Exclusão de 5 registros](prints/05_exclusao_5_registros.png)

---

## 5️⃣ Resultado final

```sql
SELECT nome, duracao_min, nota
FROM conteudos
ORDER BY nota DESC, nome;

SELECT
    ROUND(AVG(duracao_min), 1) AS media_duracao_min,
    ROUND(AVG(nota), 1)        AS media_nota
FROM conteudos;
```

![Print 06 - Resultado final do catálogo](prints/06_resultado_final.png)

---

## ▶️ Como reproduzir

Com o PostgreSQL instalado e o servidor em execução:

```bash
# Opção 1: rodar o script completo (banco novo)
psql -h localhost -p 5432 -U postgres -f sql/script_completo.sql

# Opção 2: rodar etapa por etapa
psql -h localhost -p 5432 -U postgres -f sql/01_criar_banco_e_tabela.sql
psql -h localhost -p 5432 -U postgres -d streaming -f sql/02_inserir_20_registros.sql
psql -h localhost -p 5432 -U postgres -d streaming -f sql/03_atualizar_5_registros.sql
psql -h localhost -p 5432 -U postgres -d streaming -f sql/04_apagar_5_registros.sql
psql -h localhost -p 5432 -U postgres -d streaming -f sql/05_resultado_final.sql
```

> Nos prints deste trabalho, o servidor local foi iniciado na porta **5433**.
> Em uma instalação padrão, use a porta **5432**.

---

## 💾 Backup do banco

O arquivo `dump/streaming_dump.sql` foi gerado com:

```bash
pg_dump -h 127.0.0.1 -p 5433 -U postgres -d streaming -f dump/streaming_dump.sql
```

Para restaurar:

```bash
psql -h localhost -p 5432 -U postgres -c "CREATE DATABASE streaming;"
psql -h localhost -p 5432 -U postgres -d streaming -f dump/streaming_dump.sql
```

---

## 🔗 Repositório

**GitHub:** https://github.com/julio09-dot/aula03-streaming-postgresql
