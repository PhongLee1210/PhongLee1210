import json, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

font_path, output_path = sys.argv[1], sys.argv[2]
words = sys.argv[3:]
font = TTFont(font_path)
glyph_set = font.getGlyphSet()
cmap = font.getBestCmap()
units_per_em = font["head"].unitsPerEm
LETTER_SPACING = -20

result = {"unitsPerEm": units_per_em, "words": {}}
for word in words:
    letters, cursor_x = [], 0
    for character in word:
        glyph_name = cmap[ord(character)]
        glyph = glyph_set[glyph_name]
        pen = SVGPathPen(glyph_set)
        glyph.draw(pen)
        bounds_pen = BoundsPen(glyph_set)
        glyph.draw(bounds_pen)
        letters.append({"char": character, "x": cursor_x, "d": pen.getCommands(), "bounds": bounds_pen.bounds})
        cursor_x += glyph.width + LETTER_SPACING
    result["words"][word] = {"letters": letters, "advance": cursor_x - LETTER_SPACING}
json.dump(result, open(output_path, "w"))
print({w: v["advance"] for w, v in result["words"].items()}, units_per_em)
