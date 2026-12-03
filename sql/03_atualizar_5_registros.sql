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
