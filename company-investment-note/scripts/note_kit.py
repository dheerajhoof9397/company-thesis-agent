"""House-style Word note. Inline markup: **bold**, __underline__, *italic*, [3] = small source ref."""
import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL, WD_COLOR_INDEX, WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY, BLUE, GREY = "1F3864", RGBColor(0, 0, 0xC8), RGBColor(0x59, 0x59, 0x59)
TOK = re.compile(r"(\*\*.+?\*\*|__.+?__|\*.+?\*|(?:\[(?:\d+|[A-Z]{2,3}\d+)\])+)")

class Note:
    def __init__(self, size=10.5):
        self.d, self.size = Document(), size
        s = self.d.sections[0]
        s.page_width, s.page_height = Inches(8.27), Inches(11.69)
        s.left_margin = s.right_margin = Inches(0.8)
        s.top_margin = s.bottom_margin = Inches(0.65)
        self.width = 8.27 - 1.6
        st = self.d.styles["Normal"]
        st.font.name, st.font.size = "Calibri", Pt(size)
        st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
        st.paragraph_format.space_after, st.paragraph_format.line_spacing = Pt(6), 1.05

    def _runs(self, p, text, size=None, bold=False, italic=False, color=None, under=False):
        for t in filter(None, TOK.split(text)):
            b, i, u, ref = bold, italic, under, False
            if t.startswith("**") and len(t) > 4:
                self._runs(p, t[2:-2], size, True, italic, color, under); continue
            if t.startswith("__") and len(t) > 4:
                self._runs(p, t[2:-2], size, bold, italic, color, True); continue
            if re.fullmatch(r"(\[(\d+|[A-Z]{2,3}\d+)\])+", t): ref = True
            elif t.startswith("*") and t.endswith("*") and len(t) > 2: t, i = t[1:-1], True
            r = p.add_run(t); r.bold, r.italic, r.underline = b, i, u
            if size: r.font.size = Pt(size)
            if color is not None: r.font.color.rgb = color
            if ref: r.font.size, r.font.color.rgb, r.bold = Pt(7), GREY, False
        return p

    def title(self, text, date):
        p = self.d.add_paragraph()
        p.paragraph_format.tab_stops.add_tab_stop(Inches(self.width), WD_TAB_ALIGNMENT.RIGHT)
        r = p.add_run(text.upper()); r.bold = r.underline = True
        r.font.size, r.font.highlight_color = Pt(12), WD_COLOR_INDEX.YELLOW
        p.add_run("\t" + date).bold = True

    def heading(self, topic, takeaway="", new_page=False):
        """Topic in capitals, then the conclusion of the section as a sentence."""
        p = self.d.add_paragraph(style="Heading 1")
        f = p.paragraph_format
        f.space_before, f.space_after, f.keep_with_next, f.page_break_before = Pt(10), Pt(5), True, new_page
        for t, u in ((topic.upper(), True), (": " + takeaway if takeaway else "", False)):
            r = p.add_run(t); r.bold, r.underline = True, u
            r.font.name, r.font.size, r.font.color.rgb = "Calibri", Pt(11.5), RGBColor(0, 0, 0)
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW

    def para(self, text, **kw):
        p = self._runs(self.d.add_paragraph(), text, **kw); p.alignment = AL.JUSTIFY; return p

    def bullet(self, text):
        p = self._runs(self.d.add_paragraph(style="List Bullet"), text)
        p.paragraph_format.space_after = Pt(3); return p

    def quote(self, text, who):
        """Only words actually retrieved from a source or given by the user."""
        p = self.d.add_paragraph(); p.paragraph_format.left_indent = p.paragraph_format.right_indent = Inches(0.3)
        self._runs(p, f"\u201c{text}\u201d \u2013 {who}", size=self.size - 0.5, italic=True, color=GREY)

    def table(self, rows, widths=None, bold=(), shade=(), inputs=(), size=8.5, text_cols=(0,)):
        """rows[0] is the header. bold/shade/inputs are row numbers; inputs print blue (assumptions)."""
        n = len(rows[0]); t = self.d.add_table(len(rows), n); t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        widths = widths or [self.width * 0.32] + [self.width * 0.68 / (n - 1)] * (n - 1)
        for j, x in enumerate(widths): t.columns[j].width = Inches(x)
        for i, row in enumerate(rows):
            trp = t.rows[i]._tr.get_or_add_trPr(); trp.append(OxmlElement("w:cantSplit"))
            if i == 0: trp.append(OxmlElement("w:tblHeader"))
            for j, v in enumerate(row):
                c = t.cell(i, j); c.width = Inches(widths[j]); p = c.paragraphs[0]
                p.paragraph_format.space_after, p.paragraph_format.line_spacing = Pt(1), 1.0
                p.paragraph_format.keep_with_next = i < len(rows) - 1
                p.alignment = AL.LEFT if j in text_cols else AL.RIGHT
                sub = str(row[0]).startswith("  ")
                col = RGBColor(255, 255, 255) if i == 0 else BLUE if i in inputs and j else None
                self._runs(p, str(v).strip(), size=size, bold=i == 0 or i in bold, italic=sub and i > 0, color=col)
                if sub and j == 0: p.paragraph_format.left_indent = Inches(0.1)
                fill = NAVY if i == 0 else "DCE6F1" if i in shade else None
                pr = c._tc.get_or_add_tcPr()
                b = OxmlElement("w:tcBorders"); e = OxmlElement("w:bottom")
                for k, x in (("val", "single"), ("sz", "4"), ("color", "BFBFBF")): e.set(qn("w:" + k), x)
                b.append(e); pr.append(b)
                if fill:
                    s = OxmlElement("w:shd")
                    for k, x in (("val", "clear"), ("color", "auto"), ("fill", fill)): s.set(qn("w:" + k), x)
                    pr.append(s)
        self.d.add_paragraph().paragraph_format.space_after = Pt(2)

    def sources(self, items):
        self.heading("Sources")
        for i, (label, url) in enumerate(items, 1):
            p = self.d.add_paragraph(); p.paragraph_format.space_after, p.paragraph_format.line_spacing = Pt(0), 1.0
            p.add_run(f"[{i}] {label}. ").font.size = Pt(8)
            if url:
                h = OxmlElement("w:hyperlink")
                h.set(qn("r:id"), self.d.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True))
                r = p.add_run("Link"); r.font.size, r.font.color.rgb, r.underline = Pt(8), BLUE, True
                h.append(r._r); p._p.append(h)

    def save(self, path): self.d.save(path)
