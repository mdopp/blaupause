# Blaupause

How the household's projects are built: the rules, the files a project starts
with, and the check that says whether a project follows them. One source; a
rule is changed here, never in a single project.

**Auf Deutsch, in einem Satz:** Jedes Projekt startet mit denselben Regeln für
Sicherheit, Aussehen, Dokumentation und Zusammenarbeit, und eine Änderung kommt
erst zum Besitzer, wenn alle Prüfungen sie für gut halten.

| Folder | What |
|---|---|
| [`regeln/`](regeln/) | the rules, each with how it is held: by a check, by the reviewer or by the owner |
| [`vorlage/`](vorlage/) | the files a project copies |
| [`pruefer/`](pruefer/) | what the reading AI reviewer asks, what it may do, how it answers |
| [`scripts/`](scripts/) | `blaupause.py <project>`: what a project still lacks |

## The way of a change

1. Somebody opens a pull request and says what it should do.
2. The fixed tests run at GitHub: security, look, structure, function.
3. The AI reviewer reads it against the rules. It runs nothing and approves nothing.
4. Anything missing goes back to the author as a list. The owner is not asked.
5. Only a change that meets everything reaches the owner, with pictures before
   and after and two sentences: what, and what for.
6. Their yes merges it. What is installed is a separate decision.

A change of the owner's own agent takes the same way. It waits for the owner's yes only
where it touches what is the owner's (`vorlage/.github/CODEOWNERS`).

## What lives elsewhere, and stays there

- The look: tokens, components and page patterns are [mdopp/gestaltung](https://github.com/mdopp/gestaltung).
- The gates' scripts (`ratchet.py`, `ablaeufe.py`, `pins.sh`, `loc.sh`, `copies.sh`) are
  [mdopp/laib](https://github.com/mdopp/laib) `werkstatt/scaffold/repo/scripts/`.

## Use

```
python3 scripts/blaupause.py ../my-project   # what is missing; exit 1 if anything is
```

## License

Copyright 2026-2027 Michael Dopp. [Apache License 2.0](LICENSE): use it, change it,
sell it, also without showing your code. Keep the [NOTICE](NOTICE) with its name
in what you pass on. A contribution comes under the same license.
What you copy from `vorlage/` into a project of your own needs no notice.
