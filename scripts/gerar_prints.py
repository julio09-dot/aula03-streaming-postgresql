"""
Converte os logs reais de execucao (prints/fontes/*.txt) em imagens de
terminal (prints/*.png) para colocar no README.

Uso:
    python scripts/gerar_prints.py
"""

from __future__ import annotations

import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONTES = ROOT / "prints" / "fontes"
SAIDA = ROOT / "prints"

FONT_DIR = Path("C:/Windows/Fonts")
MONO = FONT_DIR / "consola.ttf"
MONO_BOLD = FONT_DIR / "consolab.ttf"
UI = FONT_DIR / "segoeui.ttf"

BG = (30, 30, 30)
WIN = (12, 12, 12)
BAR = (43, 43, 43)
BORDER = (66, 66, 66)
FG = (208, 208, 208)
CMD = (242, 242, 242)
PROMPT = (78, 201, 120)
COMMENT = (106, 153, 85)
ERROR = (244, 91, 91)
HEADER = (86, 156, 214)
DIM = (130, 130, 130)
TITLE = (220, 220, 220)

FONT_SIZE = 16
LINE_H = 25
PAD_X = 22
PAD_Y = 18
BAR_H = 44

PROMPT_RE = re.compile(r"^((?:postgres|streaming)=[#-] )")
SHELL_RE = re.compile(r"^(PS [^>]+> )")


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    if path.exists():
        return ImageFont.truetype(str(path), size)
    return ImageFont.load_default(size=size)


def wrap(line: str, max_chars: int) -> list[str]:
    if len(line) <= max_chars:
        return [line]
    out: list[str] = []
    current = ""
    for word in line.split(" "):
        candidate = f"{current} {word}".strip()
        if len(candidate) > max_chars and current:
            out.append(current)
            current = word
        else:
            current = candidate
    if current:
        out.append(current)
    return out


def render(txt_path: Path) -> Path:
    raw = txt_path.read_text(encoding="utf-8").splitlines()
    title = "PostgreSQL 17 - psql"
    if raw and raw[0].startswith("@@TITLE "):
        title = raw[0][len("@@TITLE ") :]
        raw = raw[1:]

    lines: list[str] = []
    for line in raw:
        lines.extend(wrap(line, 120))

    mono = font(MONO, FONT_SIZE)
    mono_bold = font(MONO_BOLD, FONT_SIZE)
    ui = font(UI, 13)

    probe = Image.new("RGB", (10, 10))
    probe_draw = ImageDraw.Draw(probe)
    char_w = probe_draw.textlength("M", font=mono)
    max_chars = max((len(line) for line in lines), default=40)
    width = max(880, int(max_chars * char_w) + PAD_X * 2 + 24)
    width = min(width, 1720)
    height = BAR_H + PAD_Y * 2 + max(1, len(lines)) * LINE_H + 8

    img = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(img)

    # Janela
    draw.rounded_rectangle(
        (10, 10, width - 10, height - 10), radius=9, fill=WIN, outline=BORDER, width=1
    )
    # Barra de titulo
    draw.rounded_rectangle((10, 10, width - 10, 10 + BAR_H), radius=9, fill=BAR)
    draw.rectangle((10, 10 + BAR_H - 10, width - 10, 10 + BAR_H), fill=BAR)

    for i, color in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        cx = 30 + i * 21
        cy = 10 + BAR_H // 2
        draw.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=color)

    tw = draw.textlength(title, font=ui)
    draw.text(((width - tw) / 2, 10 + (BAR_H - 16) / 2), title, font=ui, fill=TITLE)

    # Cabecalhos de tabela: linha seguida por separador -----+-----
    header_rows = set()
    for i in range(len(lines) - 1):
        if re.match(r"^\s*-+\+-+", lines[i + 1]):
            header_rows.add(i)

    y = 10 + BAR_H + PAD_Y
    x0 = PAD_X + 8
    for i, line in enumerate(lines):
        x = x0
        color = FG
        use_font = mono
        rest = line

        m = PROMPT_RE.match(line)
        ms = SHELL_RE.match(line)
        if m:
            prefix = m.group(1)
            rest = line[len(prefix) :]
            draw.text((x, y), prefix, font=mono_bold, fill=PROMPT)
            x += draw.textlength(prefix, font=mono_bold)
            use_font = mono
            color = CMD
        elif ms:
            prefix = ms.group(1)
            rest = line[len(prefix) :]
            draw.text((x, y), prefix, font=mono_bold, fill=(86, 182, 194))
            x += draw.textlength(prefix, font=mono_bold)
            use_font = mono_bold
            color = CMD
        elif line.strip().startswith("--"):
            color = COMMENT
        elif "ERROR" in line or "ERRO" in line:
            color = ERROR
        elif i in header_rows:
            color = HEADER
            use_font = mono_bold
        elif re.match(r"^\(\d+ rows?\)$", line.strip()):
            color = DIM
        elif line.startswith('Table "') or line.startswith("Tabela "):
            color = (197, 134, 192)

        if rest:
            draw.text((x, y), rest, font=use_font, fill=color)
        y += LINE_H

    nomes = {
        "etapa1_criacao": "01_criacao_banco_tabela",
        "etapa2_insercao": "02_insercao_20_registros",
        "etapa3_20_registros": "03_20_registros",
        "etapa4_atualizacoes": "04_atualizacao_5_registros",
        "etapa5_exclusoes": "05_exclusao_5_registros",
        "etapa6_resultado_final": "06_resultado_final",
    }
    out = SAIDA / (nomes.get(txt_path.stem, txt_path.stem) + ".png")
    img.save(out)
    return out


def main() -> None:
    SAIDA.mkdir(parents=True, exist_ok=True)
    for txt in sorted(FONTES.glob("*.txt")):
        png = render(txt)
        print(f"gerado: {png}")


if __name__ == "__main__":
    main()
