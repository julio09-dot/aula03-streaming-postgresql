-- ============================================================
-- SCRIPT COMPLETO - AULA 03
-- Banco de dados de Streaming (PostgreSQL 17)
-- Execute com: psql -h 127.0.0.1 -p 5433 -U postgres -f sql/script_completo.sql
-- ============================================================

-- ############################################################
-- ARQUIVO: 01_criar_banco_e_tabela.sql
-- ############################################################

-- ============================================================
-- AULA 03 - BANCO DE DADOS DE STREAMING (PostgreSQL)
-- Etapa 1: criar o banco de dados e a tabela
-- ============================================================

-- 1.1) Criar o banco de dados (execute conectado ao banco "postgres")
CREATE DATABASE streaming;

-- 1.2) Conectar ao banco criado
\c streaming

-- 1.3) Criar a tabela com as colunas solicitadas
CREATE TABLE conteudos (
    nome        VARCHAR(150) PRIMARY KEY,
    duracao_min INTEGER      NOT NULL CHECK (duracao_min > 0),
    nota        NUMERIC(2,1) NOT NULL CHECK (nota >= 0 AND nota <= 5)
);

-- 1.4) Conferir a estrutura da tabela
\d conteudos


-- ############################################################
-- ARQUIVO: 02_inserir_20_registros.sql
-- ############################################################

-- ============================================================
-- Etapa 2: inserir 20 registros na tabela "conteudos"
-- ============================================================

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

-- Conferir a quantidade de registros inseridos
SELECT COUNT(*) AS total_registros FROM conteudos;

-- Visualizar todos os registros
SELECT nome, duracao_min, nota
FROM conteudos
ORDER BY nota DESC, nome;


-- ############################################################
-- ARQUIVO: 03_atualizar_5_registros.sql
-- ############################################################

-- ============================================================
-- Etapa 3: atualizar 5 registros (duração e/ou nota)
-- ============================================================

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

-- Conferir os 5 registros atualizados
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


-- ############################################################
-- ARQUIVO: 04_apagar_5_registros.sql
-- ############################################################

-- ============================================================
-- Etapa 4: apagar 5 registros
-- ============================================================

-- 1)
DELETE FROM conteudos WHERE nome = 'Sex Education';

-- 2)
DELETE FROM conteudos WHERE nome = 'Loki';

-- 3)
DELETE FROM conteudos WHERE nome = 'Bridgerton';

-- 4)
DELETE FROM conteudos WHERE nome = 'The Umbrella Academy';

-- 5)
DELETE FROM conteudos WHERE nome = 'La Casa de Papel';

-- Conferir a quantidade restante (20 - 5 = 15)
SELECT COUNT(*) AS total_registros FROM conteudos;


-- ############################################################
-- ARQUIVO: 05_resultado_final.sql
-- ############################################################

-- ============================================================
-- Etapa 5: resultado final
-- ============================================================

-- Quantidade de registros restantes
SELECT COUNT(*) AS total_registros FROM conteudos;

-- Catálogo final, ordenado da maior para a menor nota
SELECT nome, duracao_min, nota
FROM conteudos
ORDER BY nota DESC, nome;

-- Estatísticas gerais do catálogo
SELECT
    ROUND(AVG(duracao_min), 1) AS media_duracao_min,
    ROUND(AVG(nota), 1)        AS media_nota
FROM conteudos;

