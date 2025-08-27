
# Minimal homoglyph map. Extend as needed.
HOMOGLYPHS = {
    "a": ["a", "\u0430", "\u1d43", "\uFF41"],
    "e": ["e", "\u0435", "\u212F", "\u1D49", "\uFF45"],
    "i": ["i", "\u0456", "\u1D62", "\uFF49"],
    "o": ["o", "\u043E", "\u1D52", "\uFF4F"],
    "c": ["c", "\u0441", "\u1D9C", "\uFF43"],
    "p": ["p", "\u0440", "\u1D56", "\uFF50"],
    "x": ["x", "\u0445", "\u1D8D", "\uFF58"],
    "y": ["y", "\u0443", "\u1E8F", "\uFF59"],
    "d": ["d", "\u0501", "\u1D48", "\uFF44"],
    "h": ["h", "\u04BB", "\u1D4F", "\uFF48"],
    "k": ["k", "\u1D4F", "\uFF4B"],
}

ZERO_WIDTHS = ["\u200B", "\u200C", "\u200D", "\u2060"]

def sprinkle_zero_width(s: str, every: int = 3) -> str:
    out = []
    for idx, ch in enumerate(s):
        out.append(ch)
        if idx % every == 0 and idx != 0:
            out.append(ZERO_WIDTHS[idx % len(ZERO_WIDTHS)])
    return "".join(out)

def to_homoglyphs(s: str, intensity: float = 0.3) -> str:
    import random
    out = []
    for ch in s:
        if ch.lower() in HOMOGLYPHS and random.random() < intensity:
            variants = HOMOGLYPHS[ch.lower()]
            rep = random.choice(variants)
            out.append(rep)
        else:
            out.append(ch)
    return "".join(out)
