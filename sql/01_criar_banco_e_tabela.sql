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
