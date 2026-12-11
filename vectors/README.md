# Conformance vectors

This folder holds the shared test vectors for the Termpaper protocol (`../termpaper-rfc.md`, cited there as [FIXTURES]). Every file is plain JSON. An implementation loads the files it needs and checks that its own code produces exactly the expected values, so two implementations that both pass agree with each other on the wire.

Termpaper (<https://github.com/hanoixan/Termpaper>) consumes this repository as a git submodule at `spec/`: its TypeScript tests (`tests/protocol/*.test.ts`), its Python client's tests (`clients/python/tests/`) and its C client's tests (`clients/c/tests/`) all load `spec/vectors/`, so a change in one implementation that breaks agreement fails everywhere.

| File | Contents |
|---|---|
| `wire.json` | `parse`: message bodies and their parts; `malformed`: bodies that must be rejected; `numbers`: decimal values and whether they are valid; `encodeInput` / `encodeOutput`: messages and their exact bytes |
| `fnv.json` | FNV-1a 64 of single strings, and chains of message bodies with the hash after each |
| `keys.json` | Scope keys from (PID, PID bits, random bits), and Base62 encodings |
| `multipart.json` | Timed sequences of message parts (RFC 3.6: `p` on every part but the last, `q` on every part but the first) and the messages they assemble into, including what is discarded or ignored. A terminal's assembler and a client's input assembler run them |
| `input.json` | The input-direction scanner (RFC 2.7): stdin as a client reads it, and the keys and message bodies it gives (a lone SOH, cancels, the length limit) |
| `scopes.json` | Terminal-side scripts: messages sent to a pane and the exact replies expected. Short ids are random (RFC 6.3), so a script lists in `draws` what the terminal's random source draws, in order; a runner feeds the terminal those draws. A draw already issued is skipped, never reused. A client can play these scripts against a fake terminal, or feed itself the scripts' `sr` and lapsed `hr` replies |
| `page-input.json` | Input to pages (RFC 7.4): the bodies a client sends for a page's input options (`fo`, `ac`, `rf`, only where they differ from the defaults) with the config a terminal reads from each, and `ie` bodies with the event a client makes of them |
| `content.json` | Line feed content (RFC 8.2 to 8.4): `c` bodies and the placement, blending and line feeds they parse to, malformed `c` bodies, and the keys a client sends for each call, in order |
| `client.json` | What a client does with an `x` the terminal sends to its scope: which listener gets it, and with what data |
| `canvas.json` | Canvas address mode: `td` messages and the definitions they make (defaults, every key, grids, clipping), malformed `td`, glyph-run selection, and the exact bodies the Python and C helpers send (`c_keys` is the C helper's `keys` argument) |

All hashes and keys were produced by a reference implementation. When adding a vector, compute its expected value independently, then run every implementation's suite against it (for Termpaper, `npm test`, `cd clients/python && python -m pytest`, and `clients/c/tests/build.bat` or `build.sh`, with the submodule pointed at your change).

The vectors are licensed MIT OR Apache-2.0 (`../LICENSES/MIT.txt`, `../LICENSES/Apache-2.0.txt`), so any implementation can copy them.
