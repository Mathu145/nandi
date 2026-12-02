# Śrī Rudram vollständig: Namakam (Anuvākas 1–11) und Camakam (Anuvākas 1–11), sasvara.
# Verwendet die Daten aus namakam_text.py und camakam_text.py (keine Doppelung).
import namakam_text, camakam_text
U = [("n" + uid, n, "nam" if n != "E" else None, lines) for uid, n, g, lines in namakam_text.U] + \
    [("c" + uid, n, "cam" if n != "E" else None, lines) for uid, n, g, lines in camakam_text.U]
