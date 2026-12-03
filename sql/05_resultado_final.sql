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
