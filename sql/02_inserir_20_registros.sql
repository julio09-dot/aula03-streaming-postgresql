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
