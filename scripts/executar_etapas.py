"""
Executa as etapas do trabalho em um PostgreSQL local e salva a saida real
de cada comando em prints/fontes/*.txt (esses arquivos viram os prints .png).

Uso (com o servidor PostgreSQL ja iniciado na porta 5433):
    python scripts/executar_etapas.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SQL_DIR = ROOT / "sql"
FONTES = ROOT / "prints" / "fontes"

PSQL = Path(os.environ.get("PSQL_BIN", r"C:\Users\I1D35\AppData\Local\Temp\opencode\pgsql-edb\pgsql\bin\psql.exe"))
HOST = os.environ.get("PGHOST", "127.0.0.1")
PORT = os.environ.get("PGPORT", "5433")
USER = os.environ.get("PGUSER", "postgres")
DB = "streaming"

ENV = os.environ.copy()
ENV["PGCLIENTENCODING"] = "UTF8"
ENV["LC_MESSAGES"] = "C"
ENV["LANG"] = "C"
ENV["PGTZ"] = "UTC"

BASE = [str(PSQL), "-h", HOST, "-p", PORT, "-U", USER, "-X", "-P", "pager=off"]


def run(db: str, sql: str) -> str:
    """Executa um comando e devolve a saida (stdout + stderr)."""
    result = subprocess.run(
        [*BASE, "-d", db, "-c", sql],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=ENV,
    )
    out = result.stdout.rstrip("\n")
    err = result.stderr.rstrip("\n")
    if result.returncode != 0:
        raise RuntimeError(f"Falhou: {sql}\n{out}\n{err}")
    return "\n".join(part for part in (out, err) if part)


def run_meta(db: str, meta: str) -> str:
    """Executa um comando meta do psql, como \\d."""
    result = subprocess.run(
        [*BASE, "-d", db, "-c", meta],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=ENV,
    )
    if result.returncode != 0:
        raise RuntimeError(f"Falhou: {meta}\n{result.stdout}\n{result.stderr}")
    return (result.stdout + result.stderr).rstrip("\n")


def statements(path: Path) -> list[str]:
    """Le um arquivo .sql e devolve os comandos (sem comentarios)."""
    text = path.read_text(encoding="utf-8")
    lines = [line for line in text.splitlines() if not line.strip().startswith("--")]
    body = "\n".join(lines)
    return [part.strip() for part in body.split(";") if part.strip()]


def command_lines(prompt: str, sql: str) -> list[str]:
    lines = sql.splitlines()
    rendered = [f"{prompt}=# {lines[0]}"]
    rendered += [f"{prompt}-# {line}" for line in lines[1:]]
    if not rendered[-1].rstrip().endswith(";"):
        rendered[-1] += ";"
    return rendered


def block(prompt: str, sql: str, output: str) -> list[str]:
    return [*command_lines(prompt, sql), output, ""]


def write(name: str, title: str, lines: list[str]) -> None:
    FONTES.mkdir(parents=True, exist_ok=True)
    path = FONTES / name
    path.write_text(f"@@TITLE {title}\n" + "\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"gravado: {path}")


def main() -> None:
    if not PSQL.exists():
        sys.exit(f"psql nao encontrado em {PSQL}. Defina PSQL_BIN.")

    # Garante que o banco sera criado do zero (esta limpeza nao aparece nos prints).
    subprocess.run(
        [*BASE, "-d", "postgres", "-c", "DROP DATABASE IF EXISTS streaming WITH (FORCE);"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=ENV,
        check=True,
    )

    # ---------------- Etapa 1: banco + tabela ----------------
    db_out = run("postgres", "CREATE DATABASE streaming;")
    table_sql = (
        "CREATE TABLE conteudos (\n"
        "    nome        VARCHAR(150) PRIMARY KEY,\n"
        "    duracao_min INTEGER      NOT NULL CHECK (duracao_min > 0),\n"
        "    nota        NUMERIC(2,1) NOT NULL CHECK (nota >= 0 AND nota <= 5)\n"
        ");"
    )
    table_out = run(DB, table_sql)
    desc_out = run_meta(DB, r"\d conteudos")

    log1 = [
        "PS C:\\Users\\I1D35\\Desktop\\BCD\\aula.03> psql -h 127.0.0.1 -p 5433 -U postgres",
        "psql (17.6)",
        'Type "help" for help.',
        "",
        "postgres=# CREATE DATABASE streaming;",
        db_out,
        "postgres=# \\c streaming",
        f'You are now connected to database "{DB}" as user "{USER}".',
        "",
        *command_lines(DB, table_sql),
        table_out,
        "",
        f"{DB}=# \\d conteudos",
        desc_out,
    ]
    write("etapa1_criacao.txt", "Etapa 1 - Criacao do banco e da tabela", log1)

    # ---------------- Etapa 2: insercao ----------------
    s2 = statements(SQL_DIR / "02_inserir_20_registros.sql")
    assert len(s2) == 3, s2
    insert_out = run(DB, s2[0])
    count_out = run(DB, s2[1])
    select20_out = run(DB, s2[2])

    log2 = block(DB, s2[0], insert_out) + block(DB, s2[1], count_out)
    write("etapa2_insercao.txt", "Etapa 2 - Insercao dos 20 registros", log2)

    log3 = block(DB, s2[2], select20_out)
    write("etapa3_20_registros.txt", "Etapa 3 - Conferencia dos 20 registros", log3)

    # ---------------- Etapa 4: atualizacoes ----------------
    s3 = statements(SQL_DIR / "03_atualizar_5_registros.sql")
    assert len(s3) == 6, s3
    log4: list[str] = []
    for sql in s3[:5]:
        log4 += block(DB, sql, run(DB, sql))
    log4 += block(DB, s3[5], run(DB, s3[5]))
    write("etapa4_atualizacoes.txt", "Etapa 4 - Atualizacao de 5 registros", log4)

    # ---------------- Etapa 5: exclusoes ----------------
    s4 = statements(SQL_DIR / "04_apagar_5_registros.sql")
    assert len(s4) == 6, s4
    log5: list[str] = []
    for sql in s4[:5]:
        log5 += block(DB, sql, run(DB, sql))
    log5 += block(DB, s4[5], run(DB, s4[5]))
    write("etapa5_exclusoes.txt", "Etapa 5 - Exclusao de 5 registros", log5)

    # ---------------- Etapa 6: resultado final ----------------
    s5 = statements(SQL_DIR / "05_resultado_final.sql")
    assert len(s5) == 3, s5
    log6 = block(DB, s5[1], run(DB, s5[1])) + block(DB, s5[2], run(DB, s5[2]))
    write("etapa6_resultado_final.txt", "Etapa 6 - Resultado final do catalogo", log6)

    print("Etapas executadas com sucesso.")


if __name__ == "__main__":
    main()
