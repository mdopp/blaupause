# Review and ownership

*Kurz: Wer Code ändert, ändert nicht nebenbei die Prüfungen. Zum Besitzer kommt nur, was alles erfüllt.*

| # | Rule | Held by |
|---|---|---|
| P1 | The tests for security and look, the rules, the reviewer and the sensitive code belong to the owner (`CODEOWNERS`). Anybody may propose a change; it counts only with the owner's yes. | check (GitHub ruleset) |
| P2 | Nobody but the owner and the household's agent has write access. Others work from a fork. | owner |
| P3 | The agent has an account of its own. GitHub lets nobody approve their own change, so the owner's account must not be the author. | owner |
| P4 | A change is merged only with every required check green, and the checks run on the state that will be merged. | check (GitHub ruleset) |
| P5 | The AI reviewer sends back what misses a rule, with the rule's number and what would meet it. | reviewer |
| P6 | The reviewer reads only. It never runs the change, holds no key and its yes never suffices alone: a text can deceive it. | the reviewer's set-up |
| P7 | A baseline, a cap or an exception list may only shrink without the owner. | check, owner |

## Two rulesets on `main` (owner, 2026-12-29)

1. **„main nur bei grün“**: the required checks, no force push, no deletion. Nobody is exempt, the agent neither.
2. **„Fremde Änderungen brauchen ein Ja“**: one approval by the code owner. Only the agent's account is exempt,
   and only through a pull request. Measured before: with the list as it is, 59 of the last 60 changes to Homes
   would have waited for the owner, and half of them with a narrower one.

So a change of somebody else always ends with the owner. The agent's runs on once every check is green, and still
asks first where it opens an address, gives a right or removes something.

A project whose release merges itself with GitHub's own token cannot have the second one: a personal project may
not exempt it. There P2 holds alone; nobody else gets write access before that is solved.
