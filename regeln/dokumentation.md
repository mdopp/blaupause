# Documentation

*Kurz: Was ein Mensch sieht, steht in Alltagsworten da. Warum etwas so ist, steht bei der Entscheidung.*

| # | Rule | Held by |
|---|---|---|
| D1 | Every behaviour a person sees is a numbered scenario in plain German with a test that names it (`docs/ABLAEUFE.md`). | check (`ablaeufe.py`) |
| D2 | A decision that binds later work is an ADR: context, decision, consequences, and the owner's words where they decided. | reviewer |
| D3 | The documents a change makes wrong are corrected in the same change. | reviewer |
| D4 | Code, commits and documents are English; what a person reads in the product is in their language. | reviewer |
| D5 | Facts that can be read from the code are generated, not written. | check where one exists |
| D6 | `AGENTS.md` is the one entrance for every coding agent; `CLAUDE.md` only points to it. | check (`blaupause.py`) |
