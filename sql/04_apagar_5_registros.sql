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
