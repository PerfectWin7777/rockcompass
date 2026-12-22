# Third-party files shipped with the Typst engine

These files are copied unchanged (examples and documentation removed) so that
RockCompass renders with Typst without downloading anything. Each folder keeps
its own licence file.

| Files | Version | Licence |
| --- | --- | --- |
| `packages/preview/lilaq` | 0.6.0 | MIT |
| `packages/preview/elembic` | 1.1.1 | MIT or Apache-2.0 |
| `packages/preview/komet` | 0.1.0, 0.2.0 | MIT |
| `packages/preview/suiji` | 0.5.1 | MIT |
| `packages/preview/tiptoe` | 0.4.0 | MIT |
| `packages/preview/zero` | 0.6.1 | MIT |
| `packages/preview/mitex` | 0.2.8 | Apache-2.0 |
| `fonts/rc*.otf` (Latin Modern, renamed) | 2.004 | GUST Font License (`fonts/GUST-FONT-LICENSE.txt`) |
| `fonts/Amiri-Regular.ttf` (Amiri, unchanged) | 1.000 | SIL Open Font License 1.1 (`fonts/OFL-Amiri.txt`) |

The fonts are Latin Modern Roman, Sans and Mono at each design size LaTeX's
`lmodern` uses (5 to 17 pt). Typst picks a font by family name only, and all
Latin Modern design sizes share one name, so each size is renamed to its own
family (`RC Roman 8`, `RC Sans 10`...) by `scripts/build_fonts.py`. Only the
names change, never the glyphs; the GUST Font License asks for a new name on
any modified font, which this is.

Amiri, by Khaled Hosny, draws Arabic labels: Typst falls back to it for the
characters Latin Modern lacks, and LuaLaTeX uses it through babel. It is shipped
unchanged, under its own name, as the OFL allows.

`packages/rockcompass/rc` is RockCompass's own drawing layer (MIT, like the rest of RockCompass).
