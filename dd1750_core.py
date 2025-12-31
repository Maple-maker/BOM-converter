# dd1750_core.py
# HARD-STABLE CORE — DO NOT EDIT SYMBOL NAMES
# Version: 2025-12-31.STABLE
__VERSION__ = "2025-12-31.v4-stable"
import re
import fitz  # PyMuPDF

BADWORDS = {"TOTAL", "PAGE", "FIG", "NOTE", "END ITEM"}

def clean_mat(token):
    return re.sub(r"[^0-9A-Za-z]", "", token)


def _extract_pdf_text_rows(pdf_path):
    doc = fitz.open(pdf_path)
    items = []

    for page in doc:
        words = page.get_text("words")
        if not words:
            continue

        W = page.rect.width
        mat_x = (0.05 * W, 0.32 * W)
        desc_x = (0.33 * W, 0.82 * W)
        qty_x = (0.83 * W, 0.98 * W)

        lines = {}
        for x0, y0, x1, y1, text, *_ in words:
            key = round(y0, 1)
            lines.setdefault(key, []).append((x0, text))

        for y in sorted(lines):
            row = sorted(lines[y])
            mat = " ".join(t for x, t in row if mat_x[0] <= x <= mat_x[1]).strip()
            desc = " ".join(t for x, t in row if desc_x[0] <= x <= desc_x[1]).strip()
            qty = " ".join(t for x, t in row if qty_x[0] <= x <= qty_x[1]).strip()

            if not mat or not desc or not qty:
                continue

            if any(b in (mat + desc).upper() for b in BADWORDS):
                continue

            nums = re.findall(r"\d+", qty)
            if not nums:
                continue

            q = int(nums[-1])
            if q <= 0:
                continue

            items.append({
                "mat": clean_mat(mat),
                "desc": desc.strip(),
                "qty": q
            })

    doc.close()
    return items


# 🔒 PERMANENT SYMBOL ALIASES
# These EXIST EVEN IF CALLED BY OLD CODE

def extract_pdf_text_rows(pdf_path):
    return _extract_pdf_text_rows(pdf_path)

def extract_pdf_text_rows(pdf_path):
    return _extract_pdf_text_rows(pdf_path)


def generate_dd1750_from_pdf(
    bom_pdf,
    template_pdf,
    start_page=0,
    force_ocr=False,
    **_
):
    return _extract_pdf_text_rows(bom_pdf)
