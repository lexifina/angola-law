# Estrutura / Structure

| Pasta | O que contém |
| --- | --- |
| `constituicao/` | A Constituição da República de Angola (republicação oficial de 2021) |
| `codigos/<codigo>/` | Códigos: `codigos/codigo-penal/`, `codigos/codigo-processo-penal/` (texto do Diário da República) |
| `leis/<ano>/<NNN>-<objeto>/` | Leis da Assembleia Nacional (e da Assembleia do Povo), pelo ano e número da lei, ex. `leis/2023/012-lei-geral-do-trabalho/` |
| `decretos-legislativos-presidenciais/<ano>/<NNN>-<objeto>/` | Decretos Legislativos Presidenciais |
| `decretos-presidenciais/<ano>/<NNN>-<objeto>/` | Decretos Presidenciais |
| `decretos-executivos/<ano>/<NNN>-<objeto>/` | Decretos Executivos (e Executivos Conjuntos, `-conjunto`) |
| `decretos-lei/<ano>/…`, `decretos/<ano>/…` | Decretos-Leis e Decretos (Conselho de Ministros, antes de 2010) |
| `resolucoes/`, `avisos/`, `instrutivos/`, `directivas/`, `normas-regulamentares/`, `regulamentos/`, `cartas/`, `rectificacoes/` | Os restantes tipos, também por `<ano>/<NNN>-<objeto>/` |

Cada pasta de diploma tem um ficheiro por artigo (`art-012.md` é o artigo 12.º; `art-012-a.md` o 12.º-A), o
`preambulo.md`, `estrutura.md` (as epígrafes de Título/Capítulo/Secção, com o artigo que antecede), `formula-final.md`
(aprovação, promulgação, assinaturas) e um `README.md`. Quando o diploma aprova outro texto com numeração própria
(um regulamento, um código, um estatuto), esse texto fica em `anexo/` (`anexo-2/`, …). Um diploma sem artigos fica em
`texto.md`. Nenhuma pasta tem mais de 1.000 entradas: um tipo com mais de 1.000 diplomas num ano é dividido em blocos
de 500 números (`decretos-executivos/2022/000-499/`, `decretos-executivos/2022/500-999/`).

## Datas / Dates

Each diploma is one commit, as published, dated 12:00 Africa/Luanda on the day it took effect, repeated in its
`In-force:` trailer; `In-force-basis:` quotes the act's own entry-into-force clause, counted from the Diário da
República date (`Published:`). A diploma published from 26 May 2014 that states no day takes the default of Lei n.º 7/14,
art. 4.º, n.º 2, a) (in Luanda, the 4th day after publication), quoted in `In-force-basis:`. Any other diploma with no
such clause, or one that cannot be dated, is held, not guessed. Codes in force before 1970 are committed on
1970-01-01, the earliest date git holds, with the real day in `In-force:`. No
date in this repository is the day we downloaded anything.

## Fontes / Sources

The Constitution and the two 2020 codes are the Diário da República's own text. Everything else is LEX.AO's
transcription of the Diário da República (https://lex.ao), a secondary copy: every such commit carries
`Source-status: secondary copy (LEX.AO, <page>)` and, where LEX.AO gives one, `Official-PDF:`. Where LEX.AO has no
transcription, the text is read from the Diário da República PDF it links: its own text layer, or local OCR
(Tesseract, Portuguese) of a scan, marked `Text-source: OCR (tesseract, por)`; such copies may misread words. The
Código Civil (1966, scan of the Diário do Governo) and the Código Comercial (1888, Collecção Official images of the
Assembleia da República) are OCR texts of the original publications, without later amendments.
