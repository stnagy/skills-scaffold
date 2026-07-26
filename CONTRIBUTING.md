# Contributing

This is a read-only reference implementation. It is published to demonstrate an architecture, not to be maintained as a community project.

- **Issues and pull requests** for the legal content are not being accepted. The substance is deliberately opinionated and tied to one practice.
- **Fork freely.** Copy it, adapt it, and build your own suite on top of it. That is the intended use.
- **Keep your fork clean.** Do not commit client-confidential information, client-derived logic, exemplar work product, or dated legal authorities to a public fork. See [DISCLAIMER.md](DISCLAIMER.md).

If you find a plain error in the scaffolding (a broken link, a typo), a small correction is welcome. Anything touching legal substance should live in your own fork, tuned to your own practice and verified against current authority.

## The single-file bundle

[SCAFFOLD-SINGLE-FILE.md](SCAFFOLD-SINGLE-FILE.md) is generated, not written. It concatenates every file in the repository into one document so the whole scaffold can be handed to an assistant in a single paste. CI rebuilds it on every push to `main`.

- **Never hand-edit it.** Your changes will be overwritten on the next push. Edit the source file instead.
- **Adding a file to the repository means adding it to `ORDER`** in [tools/build_bundle.py](tools/build_bundle.py). Ordering is editorial and cannot be inferred from the filesystem, so the generator refuses to run until the two agree. CI fails by design when they do not: a file silently missing from the bundle is the failure worth preventing, and a build that goes red is cheaper than a reader who never learns a piece was left out.
- **Deleting a file means removing it from `ORDER`** as well. The same gate runs in both directions.

[tools/verify_bundle.py](tools/verify_bundle.py) re-parses the finished bundle and byte-compares every embedded file against its source. It shares no logic with the generator, which is the point — a verifier that reuses the generator's code verifies nothing.
