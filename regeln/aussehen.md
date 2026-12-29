# Look

*Kurz: Jede Seite sagt sofort, worum es geht, und gleiche Dinge sehen überall gleich aus.*

The design itself is mdopp/gestaltung: its tokens and components (ADR 0001),
the 28 page patterns (ADR 0002), the first day (ADR 0003). Here is only how a
project keeps to it.

| # | Rule | Held by |
|---|---|---|
| A1 | Colours, type, space and corners come from the shared tokens, never from a literal. | check (`farben.py` or the project's own) |
| A2 | The page patterns hold for every page a person sees. | check where a program can, reviewer for the rest |
| A3 | **Everything exists once:** one search field, one sheet, one word for one thing. | check, reviewer |
| A4 | A page that looks different after a change is shown to the owner, before and after side by side. | check (picture comparison), owner |
| A5 | Every tap answers at once and ends visibly: done, failed with the next step, or waiting with a choice. | check (tests of the states) |
| A6 | An explanation that helps stays. It goes only with the owner's yes. | owner |
| A7 | Once a month all pages are looked at side by side („Rundgang“). What is accepted becomes a rule. | owner |
