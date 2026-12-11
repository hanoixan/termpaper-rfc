# The Termpaper Protocol (OSC 1533)

The Termpaper protocol lets a program running in a terminal display rich content (HTML pages inline between its output, and live pixel canvases bound to character cells) and exchange messages with that content, using only its standard input and output. It works through a Unix PTY, Windows ConPTY, SSH and terminal multiplexers. Termpaper (<https://github.com/hanoixan/termpaper>) is its first implementation.

The number 1533 reads as "i-see" in leetspeak, as iTerm2's OSC 1337 reads as "leet": the protocol is about what a terminal can show.

This is the first public draft, and it may still change. It is an independent specification: it uses the form and tools of an Internet-Draft, but has not been submitted to the IETF.

This repository holds the specification and the conformance vectors that implementations test against.

| Path | What it is |
|---|---|
| `termpaper-rfc.md` | The specification, in kramdown-rfc Markdown |
| `vectors/` | The conformance vectors, JSON (see `vectors/README.md`) |
| `LICENSES/` | The license texts: CC-BY-4.0, MIT and Apache-2.0 |
| `REUSE.toml` | Which license covers which files (see Licensing) |

## Reading and building the draft

`termpaper-rfc.md` reads well as Markdown. To build its XML, text and HTML:

    gem install kramdown-rfc
    pip install xml2rfc
    kdrfc -h -t termpaper-rfc.md

That writes `termpaper-rfc.xml`, `termpaper-rfc.txt` and `termpaper-rfc.html`. Every push and pull request builds them in CI (`.github/workflows/build.yml`), checks them with `check-build.py`, and keeps them as an artifact of the run.

The Implementation status appendix names files such as `src-tauri/src/pty.rs`: those are paths in the Termpaper repository. How Termpaper implements the protocol is in its `docs/protocol-implementation.md`.

## Using the vectors

Each file in `vectors/` is plain JSON with inputs and the exact outputs a conforming implementation gives: parsing and encoding, FNV-1a hashes, scope keys, multipart assembly, the input scanner, terminal-side scope scripts, page input, line feed content placement and canvas definitions. An implementation's tests load the files and compare. Termpaper consumes this repository as a git submodule at `spec/`, pinned by commit, and its TypeScript, Python and C suites all run the vectors from `spec/vectors/`. Another implementation can do the same, or copy the files.

## Licensing

This repository follows the [REUSE](https://reuse.software/) specification: the license texts are in `LICENSES/`, and `REUSE.toml` says which covers which files.

- **The specification text** (`termpaper-rfc.md`) is licensed under the Creative Commons Attribution 4.0 International license (CC-BY-4.0), in `LICENSES/CC-BY-4.0.txt`.
- **The conformance vectors** (everything in `vectors/`) are licensed under either of the MIT license (`LICENSES/MIT.txt`) or the Apache License, Version 2.0 (`LICENSES/Apache-2.0.txt`), at your option, so that they can be copied into implementations under either.
- Anything else here (this README, the build check, the CI workflow) is under the same terms as the vectors.

## Contributing

A change to the wire format starts here, as a pull request that changes the specification and, where behavior is testable, the vectors. Describe the change in a "Changes since" list in the status note at the start of the specification. A change to the vectors must keep every implementation passing: for Termpaper, point its `spec/` submodule at your branch and run its TypeScript, Python and C suites, then update the submodule pin in Termpaper in the same series of changes that updates its code.

Unless you say otherwise, a contribution to the specification text is licensed CC-BY-4.0, and a contribution to the vectors is dual licensed MIT OR Apache-2.0, as above, without any additional terms or conditions.
