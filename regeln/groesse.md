# Size and simplicity

*Kurz: Klein bleiben. Wachsen darf ein Programm nur mit einem Grund und einem Ja.*

| # | Rule | Held by |
|---|---|---|
| G1 | Every program has a cap on its production lines. Raising it needs the reason beside the number and the owner's yes. | check (`loc.sh`), owner |
| G2 | Tests are not capped and not shortened to save lines. | reviewer |
| G3 | Dead code, duplicates and complexity only go down. | check (`ratchet.py`) |
| G4 | Fewer ways, layers and doubles; three similar lines beat an early abstraction; no switch for a case that cannot happen. | reviewer |
| G5 | Use what exists before building: first look for it in the project, then in its services. | reviewer |
| G6 | A large deletion is proposed first. | owner |
