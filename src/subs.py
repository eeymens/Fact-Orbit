"""Word-by-word highlighted captions as an ASS subtitle file."""
from pathlib import Path

from . import config

WORDS_PER_GROUP = 3
HIGHLIGHT = "&H0000E5FF&"  # yellow (ASS is BBGGRR)
WHITE = "&H00FFFFFF&"


def _ts(t: float) -> str:
    t = max(t, 0)
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def _esc(s: str) -> str:
    return s.replace("\\", "").replace("{", "(").replace("}", ")")


def build(words: list[dict], duration: float, number: int, out: Path) -> Path:
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {config.WIDTH}
PlayResY: {config.HEIGHT}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{config.FONT_NAME},110,{WHITE},{WHITE},&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,7,3,5,80,80,0,1
Style: Badge,{config.FONT_NAME},58,{WHITE},{WHITE},&H00000000,&H80000000,0,0,0,0,100,100,3,0,1,4,0,8,60,60,170,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [
        f"Dialogue: 1,{_ts(0)},{_ts(duration)},Badge,,0,0,0,,"
        f"{_esc(config.CHANNEL_NAME.upper())}  •  FACT #{number}"
    ]

    groups = [words[i:i + WORDS_PER_GROUP] for i in range(0, len(words), WORDS_PER_GROUP)]
    for gi, group in enumerate(groups):
        group_end = groups[gi + 1][0]["start"] if gi + 1 < len(groups) else group[-1]["end"] + 0.3
        for wi, w in enumerate(group):
            start = w["start"]
            end = group[wi + 1]["start"] if wi + 1 < len(group) else group_end
            if end <= start:
                continue
            parts = []
            for wj, other in enumerate(group):
                txt = _esc(other["word"].upper())
                if wj == wi:
                    parts.append(r"{\c" + HIGHLIGHT + r"\fscx108\fscy108}" + txt + r"{\c" + WHITE + r"\fscx100\fscy100}")
                else:
                    parts.append(txt)
            # \pos keeps captions in the lower-middle third (safe from Shorts UI)
            text = r"{\an5\pos(540,1180)}" + " ".join(parts)
            lines.append(f"Dialogue: 0,{_ts(start)},{_ts(end)},Cap,,0,0,0,,{text}")

    out.write_text(header + "\n".join(lines) + "\n", encoding="utf-8")
    return out
