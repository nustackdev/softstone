# Changelog

The version stands in `sources/softstone_display/__init__.py` and is written into the fonts. Raise it for every release.

## Next

The typeface has a new name, softstone display. It was nupen. The files, the name inside them and the css family change, the letters do not.

It is open now, under the SIL Open Font License. The fonts say so, and documents may embed them without a limit.

Four more weights: Regular 400, Medium 500, SemiBold 600 and Black 900, each with the 178 characters of Bold. Bold has not changed.

- Regular and Black are drawn, Medium and SemiBold are calculated between Regular and Bold
- White and kerning follow the weight. The heights and the line are the same in all five
- Regular and Bold are linked as one family. The others have a family of their own for older programs, and belong to the same family in those that know more than four styles
- The specimen shows the family and has a switch for the weight
- The specimen and the pictures use the marketing colors of nustack
- Until the release the files of the new weights say 0.100 too

## 0.100

The first version: Bold, 178 characters.

- Letters, figures, punctuation, signs for code, maths and money, arrows and interface marks
- Kerning by classes, for latin text and for signs that stand alone
- otf, ttf and woff2 with the same forms, widths and kerning
- One line is 1.18 em
- The underline values are those of the underscore. Browsers use them with `from-font`, see the README
- Proprietary license, stated in the fonts too
- No hinting: the ttf is smoothed at every size
