# Actual engine results

Workflow `proper-study`, version 21, digest `e49c29fd1786b5d6288c0497d85ac0abe0afb96d9508dca1824c68def1bd8eef`.
Run `03c1de71eac2736a`; seed commit `ccfabe4f94ae94f9ace963447914c885be952d7e`. Terminal disposition **ACCEPTED**.

The result JSON files are explicitly declared public derivatives of the verified engine-retained bytes. The only permitted changes are removal of current-repository-root prefixes in canonical top-level `artifact_path` strings; replacement of the driver's declared worker scratch directory, outside the repository, with `<worker-scratch>` where it begins a path in any result string; replacement of each whole home-relative path token (a tilde, a slash and what follows) in result strings with `<home-relative-path>`. The native run is unchanged; original and archived hashes and every changed JSON pointer/count are in `redaction-receipt.json`. All other input files remain exact. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/claude-pc-s04-revision-2026-12-08/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 | Archived result SHA-256 |
| --- | ---: | --- | --- | --- | --- |
| scope-gate | 0 | PASS | `7fc1745036407b4501bbeec98fb1422c9959477ee87f93d8bf6aa8b8a58413ba` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `fe2000c157f9631f1dc821c6f93079d974284c5918affdcca770805fe0ad3278` | `0b92b0896455d8aa7504412bf3eeb9c7f03769947a1b1f480f6a5bd8c7a34883` | `0b92b0896455d8aa7504412bf3eeb9c7f03769947a1b1f480f6a5bd8c7a34883` |
| research | 0 | PASS | `3e522fb9bf16618a9663457b659f2c1f52f4b3ebca2c788f45938a4577ecd79d` | `f33b6e8848d4ba7ad8f68d20f497f50b799b0dfeacd30f3ff16e6243849e0b92` | `c206c5e7c371e88e6a04339aabec9fd1bc5016427c08d76fa601809d12489ca3` |
| source-registration | 0 | PASS | `267c9726efb0c200878ee5445ed9f08c2cec7f9089cd8da301c85dcaec5ce118` | `5b8ff8a33f858d71b8831e18998910cbd3bf21c8d62879dd606020c468f35f43` | `5b8ff8a33f858d71b8831e18998910cbd3bf21c8d62879dd606020c468f35f43` |
| research-preflight | 0 | PASS | `6da3b58d706124ffd0bcadac805ca09a8ecf66a507c70149fbf526a6a94813a5` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `7921f5fe923c7297595d356427435809a90cc744bf87a660656d6e288b672cfc` | `4248cf018d2af8b61c65ec3b3608ef458f05e353fbc0f04cca777adbf85dfbdb` | `4248cf018d2af8b61c65ec3b3608ef458f05e353fbc0f04cca777adbf85dfbdb` |
| research | 1 | PASS | `f2f8c6a634469449a5a68671d7d9b6e567adfb05a8b47aee19b9dfa13a6a2615` | `2046c7da6e594dac72f83132f8a8ebc297f73d55705a6660f3b48195a1e72b48` | `2046c7da6e594dac72f83132f8a8ebc297f73d55705a6660f3b48195a1e72b48` |
| source-registration | 1 | PASS | `5a44c60266a5386d97eade03effef1cf6c148626ce206e065cce0ab6b7ce46ff` | `1489bf44e92d62a6aad27e27194116badae74435a23509b6dd9c0781f2124f3f` | `1489bf44e92d62a6aad27e27194116badae74435a23509b6dd9c0781f2124f3f` |
| research-preflight | 1 | PASS | `2b84bcb942cd27e221642407e6497627e7eaea8548cc14592c402052a2729c1f` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `41a01cd231aa2956488cdec0e6784b5e83a4aed06e672901ecbd346121b617a3` | `298694a825d00945529c7ba4e75e0072978b9d127decce88dcedf7d6902e9cd7` | `298694a825d00945529c7ba4e75e0072978b9d127decce88dcedf7d6902e9cd7` |
| author-study | 0 | PASS | `93f6564fc399f72171d9984a58aeb777dd28a2daee23411037f9c7f2489812a7` | `541fdd3f51fe6942fdf3a981e98a98d430b3ae4cfe7378b2a583676d2f780767` | `541fdd3f51fe6942fdf3a981e98a98d430b3ae4cfe7378b2a583676d2f780767` |
| study-preflight | 0 | PASS | `dc53675672882506cba4c86eb23f66259cdc877a0dc3b945bb5f4ce55c9acc44` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | PASS | `170e1d85200a2e2c7f95e85e39ffca25ee6843933303d783fd434dd65b0ef0eb` | `40ff1f5bd0fb4e2a83ed0e6c9b9d09a91e2752cb128270ce2c8644531242498b` | `40ff1f5bd0fb4e2a83ed0e6c9b9d09a91e2752cb128270ce2c8644531242498b` |
| derive-synthesis | 0 | PASS | `00640cd88865b447462c2428f44d19dd12637cfd8838b930a088f1003dc8cbee` | `ea8ffd5dcc97d4cc0e63c4f036e759a3c037746861627d21c9a084d7c78d689d` | `ea8ffd5dcc97d4cc0e63c4f036e759a3c037746861627d21c9a084d7c78d689d` |
| synthesis-preflight | 0 | PASS | `81c271d547a40eb68f2391d9bd372eac8c0e5ad8eee9fdffc470e3978c1b1173` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | PASS | `b51358eab3deb0e2adfe72145df112bb593e8137e72cbf82154024fe968dafa7` | `f56fd9c8bd69b825090484f093d78cf2863e0e4bacdee365630e49b1b7ac5572` | `f56fd9c8bd69b825090484f093d78cf2863e0e4bacdee365630e49b1b7ac5572` |
| derive-homily | 0 | PASS | `e83ab13c391b7fe15518a911b2b14d233ae2ae171ef87508c115676fdd072c1b` | `d581f0927fca172e227c10ba44e8a09ee93317ec14de12048c02040d781aef9c` | `d581f0927fca172e227c10ba44e8a09ee93317ec14de12048c02040d781aef9c` |
| homily-preflight | 0 | PASS | `ac75d639a631d9e34695712dd8e1ba58c9db973161f18c7fc929e76c2ddbdebb` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `b70a2e86850bc279d4113d5957883bc3f10842293fe50273ed32a0f5507fe510` | `56614dc9920709bec6704a3608f63f09c22d06951ba86a17d337e166ecadf9c5` | `56614dc9920709bec6704a3608f63f09c22d06951ba86a17d337e166ecadf9c5` |
| build-artifacts | 0 | PASS | `e1ab671e848436d07b4cb4ab26f5e785211c9478f21b3c74a9062b0566a0a0f3` | `1d0c45568e9385df78394dcf2eaee0e6722027b8b56fd837d7de9148eb9042d9` | `1d0c45568e9385df78394dcf2eaee0e6722027b8b56fd837d7de9148eb9042d9` |
| artifact-gates | 0 | PASS | `81d82ba2b969dc60e5242a0bfcbc712968fd7e041d9575993e48cb1a495a1a1a` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `7d3d7a82cac8b1ab5d1371d05ae31f616f0f39a206220b6adbd49d5644220622` | `b7f86978c3d96a7f3209aa3a04178092f808ac0a3e2ee66380a32a6542855985` | `b7f86978c3d96a7f3209aa3a04178092f808ac0a3e2ee66380a32a6542855985` |
| web-review | 0 | PASS | `772faae45f3d9c1e10e504269b034cb8c742a3692473c5b6e48da85dd0097adc` | `1258550bfc354de0d3610482293e0225cbb026f71cbad570e06a18223872cf16` | `1258550bfc354de0d3610482293e0225cbb026f71cbad570e06a18223872cf16` |
| install-publication | 0 | PASS | `85cd0d752cb3ece3ffc2ea4fff89845e14e315eb83776a2eccbea7e903187a4e` | `22e3d08bd6b3262885600fbc3e596a471cdab4f7f6283fdcbcab4d542f9cb8cf` | `22e3d08bd6b3262885600fbc3e596a471cdab4f7f6283fdcbcab4d542f9cb8cf` |
| publication-gates | 0 | PASS | `04b555ea834ff5af540afb0b5fabf741db85b0561388f4de626c6b9204df7a10` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 25 results over 25 packets, all of which are preserved verbatim under `packets/`.

`interventions/` holds the 17 manual interventions this run recorded. They are unencoded workflow debt, not acceptances.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
