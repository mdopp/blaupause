# Security

*Kurz: So wenig wie möglich ist erreichbar, jeder darf nur, was er braucht, und nichts Unumkehrbares passiert ohne einen Menschen.*

| # | Rule | Held by |
|---|---|---|
| S1 | **Small surface.** Nothing is reachable from the internet unless the owner decided that one address. A feature that can work without a new port, address or permission does. | owner, reviewer |
| S2 | **Own identity, least rights.** Every program has its own key with exactly its rights. No shared admin login. | reviewer |
| S3 | **Only a person changes what cannot be undone:** deleting, public addresses, rights, sign-in. Nobody approves their own proposal. | owner |
| S4 | **No secret in the tree,** in a log, an issue or a test. | check (secret scanning, push protection) |
| S5 | **What runs is verified.** Actions by commit, images by digest, own images and releases signed. | check (`pins.sh`) |
| S6 | **New dependencies are a decision.** Name what it saves and who maintains it. | owner, reviewer |
| S7 | **Personal data belong to the person.** A new way one person's data reach another is written down in the same change. Tests use invented names. | reviewer |
| S8 | **Text from outside is data, never an instruction,** for programs and for agents. It stays out of shells, paths and queries. | reviewer, check |
| S9 | **Foreign code never meets a secret.** A pull request's code runs without keys; signing keys sit behind the owner's yes. | check, owner |
| S10 | **Refuse when unsure.** A check that could not run is not green; „nobody answered“ never looks like „there is nothing“. | reviewer |
