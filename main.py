"""Write one reusable same-face AI image formula to /output/entry.txt."""

from pathlib import Path

FORMULA_LINES = (
    "SAME-FACE: paste LOCKs verbatim; edit [slots] only.",
    "FACE Mara Venn,34: long oval face, high cheeks, close-set amber eyes, thick brows, narrow upturned nose, thin upper/full lower lip, cleft chin, olive porous skin, black bob+blunt fringe, mole left of mouth, scar in right brow. Never age/slim/beautify/mirror.",
    "STYLE+LIGHT: matte gouache, dry-brush grain; palette only ink-navy/ochre/bone/oxide-red; warm 3200K key camera-left 45\u00b0, cool 5600K rim right hair edge, low contrast, no gloss/photo.",
    'TEMPLATE "[FACE],[pose=\u00be chin level],[wardrobe=ochre coat],[scene=harbour dawn],[camera=50mm waist-up],[STYLE+LIGHT]" +ref Mara-sheet(front/\u00be/profile)@.75 seed 481203.',
    "SCENES same locks: 1 Mara+tide chart, harbour. 2 fixing red bike in rain. 3 asleep, night train, coat as blanket.",
    "CHECK reject if any fails: mole/scar sides; eyes/brows/nose=sheet; bob same; key left-warm/rim right-cool; \u22644 colours; grain; 5-finger hands; no jewellery/text.",
    "Reuse: swap name/FACE/sheet; keep order/light/slots.",
)

ENTRY = "\n".join(FORMULA_LINES) + "\n"


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(ENTRY)}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
