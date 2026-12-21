# Actual engine results

Workflow `proper-study`, version 22, digest `bee5410c0b9839497ff043870bd587b2a5e50373b1ad427d4f5fc6ce9e518e47`.
Run `4f0f6bcccdad6535`; seed commit `c4e81621bdf576e35ed365f398c829b81a8ac9e0`. Terminal disposition **BLOCKED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-sunday-propers-2027-01-17/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `5ae2543b3957e59d1a17971ee33276b7b3ca8ecde3efe6f6ccfb5a68020791a5` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `3c4ab048607aac90578828270136f5c7428da632403aee9b366d23a476c7d4f1` | `b78d9410317fffa49634aa55d446cc1a20e29319aa719580f21fdbbc58a0aac3` |
| research | 0 | PASS | `6962e2d186d98d894770786264cc1af24157c68a6500efc1051f5ea44c41a765` | `9af8f2fb60519eefe3b19693fea74fea0c206188e6fbcabbe189b9849fefb4a0` |
| source-registration | 0 | PASS | `e2a7b25141d7058c8a1a76c4ff20db37c797d2b97a23f0f7199747a085473c46` | `8dc3f747fe9f43b0428cdc91c7200f8d1965d74d514682f58ab97f27dbcaf3d3` |
| research-preflight | 0 | PASS | `50d0d215213175e5cc7457e2769d7fedece39ba4f22d73b1bd2abda3ec28981c` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `bde823bdc0c41b2c74543e1da1fd7433b768843b27e80d0cbb8c50267bba3aee` | `4b48a5ebe3762a87044a8e7b22836d722c22b682518576cbeb09582a8769e3ec` |
| research | 1 | PASS | `8b1bad9f9aa0a23f7c122fe987db115a21c490639eb8c0a56273c7ebb6b901b9` | `13e93c06b83872ffa5ac203cd447cc32393d623ac9064cfc04eddead0ec4e7ed` |
| source-registration | 1 | PASS | `974742a7dfc75d9cf593713c1ed40b901bc2eff45333dc8232cb282d38d3476b` | `3506707e2e056df51ec7a91b9d447940bc5db5ab88102433b3774ed66dab513b` |
| research-preflight | 1 | PASS | `ed6e9c0564c6bd6dc506aaef7471dd1264cd01ee700f85c11bc0c6eb452182e9` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `fa11b137604b54ea59772cbcc2d896b2d0cc91904a305e9311656442104f727d` | `7bd58eb7fde0ab677bd1e2d02ae9a3cdabe2e9a7b02040e73c6ac24337cba60d` |
| author-study | 0 | PASS | `4995e1c2046686d462fa295655b82caf700a18a6b56dc93962fefa7c219dfbe5` | `520d502b688d0a615d53a986b358fa5b038e054b6bb1edb5d91033070d6a103b` |
| study-preflight | 0 | FAIL | `6e4c63cefd5394bcb90b61868985bf47c2e75f31e20f6fc0ca1b2eb1029e3d42` | `dc888f38b5f29a421506e94bce506f74944ad8b91e06815a25793f1e832af3c2` |
| author-study | 1 | BLOCKED | `bd93281ab16999e524bc01ce4984b1b81301223258ef1d36ec9488a6915fa2b4` | `6724cd46f9ef234d0f147b8e0509cc99378ca66007f6353be467d6836e15b7d3` |

The run recorded 13 results over 13 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
