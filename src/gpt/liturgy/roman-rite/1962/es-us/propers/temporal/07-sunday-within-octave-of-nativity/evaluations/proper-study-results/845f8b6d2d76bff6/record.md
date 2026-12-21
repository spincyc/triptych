# Actual engine results

Workflow `proper-study`, version 22, digest `bee5410c0b9839497ff043870bd587b2a5e50373b1ad427d4f5fc6ce9e518e47`.
Run `845f8b6d2d76bff6`; seed commit `c4e81621bdf576e35ed365f398c829b81a8ac9e0`. Terminal disposition **BLOCKED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-sunday-propers-2027-01-17/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `19a88433e59b80864ffbf937ed051d419ef0c184bbd45ec3b8337cfb2da4cf43` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `f95249b2133541e56e71d3f805a4ac3bd5c571ae2fad1b6caf5776aff4b92791` | `ee6d5ce356c1936c64354b6363cf1866140aa1123f7c471ccaef542d0d3f8f11` |
| research | 0 | PASS | `332126d0684e431037913f747bcf47ca54db92236948ae4c64c8408285362a70` | `107c7561a103e6641ca1b485a0f9c7b28752cd0547426591d71ff60b6c5b0c74` |
| source-registration | 0 | PASS | `fce7a9434131985c079c2a2161e46186c789d5cfa7a462e5734381e71f130653` | `b9c7b51e619e44d10e3b76abb3f516a42d8c253a17ab9367e8bdef9819a31690` |
| research-preflight | 0 | PASS | `2db96aca74000bde7f35f79e581a6531f71e90a74798ecdbcbdbdd1c33731613` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `6434829f1547af04288a826224e771daaa7612e816cc100f25c83e947068bf99` | `f27cbb664e46fe9e0ee51b1f38dada1551d7470c8cb325457019d4543ca00086` |
| research | 1 | PASS | `b35d94103799d00584aff0dbb458836734eaba57141cfb0dfe1895fcb80d3044` | `f5e662b0ddd15ed1ee21325b798826dfb1253fc03b527c08be1e906e49dbc17f` |
| source-registration | 1 | PASS | `ae3666514e1815435f48ff05412c4f5c6f2e87a7aa247b59576b63fee8a728e9` | `36dcae95eb1fd8e1463e76959df86d0e88d0b0a047f2c78ee4c6663a983d3394` |
| research-preflight | 1 | PASS | `3bf1fe88814f8c3115bd1429b5c4ee3ed835d5e14a2b3bb324111f53cb467b22` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `1b2e66cb0648404e480d0d1c2683927a9adbe83c1aa87951fb8c26d3dd72cac1` | `cc9fac4810a0acfe7c9c07f9ee14ac0d1c1fc3ce939d019d1a3666b12070a3cc` |
| author-study | 0 | PASS | `dca40a6045f48356f8a3da3668a9151aae5eba9a3a2bca3b6a6e98dd5560dbc9` | `c987653ab32013bce1b62481bcc7ad5ee506662fc506a15a9196fa6114393872` |
| study-preflight | 0 | FAIL | `564eb8635040b340032ffba2ec4536026a02c0f1eb4759d3c2d0c9cb46754bfc` | `fcc1eeafdae335740d0061109c1f438a0a0be9f31cf44936dd3df356d77cd328` |
| author-study | 1 | BLOCKED | `5917ba1aeaead7ff11712a20dd0c3d82299e4ea4d7d60e563b39137013be0788` | `b3c5b0fb6431727e96d82dc454aaef99cc4777e15500782836577ddabce0ad9f` |

The run recorded 13 results over 13 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
