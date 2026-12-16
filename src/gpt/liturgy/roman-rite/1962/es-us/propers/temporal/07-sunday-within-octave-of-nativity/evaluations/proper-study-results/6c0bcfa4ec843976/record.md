# Actual engine results

Workflow `proper-study`, version 22, digest `bee5410c0b9839497ff043870bd587b2a5e50373b1ad427d4f5fc6ce9e518e47`.
Run `6c0bcfa4ec843976`; seed commit `2ec9582349588d378fb4a57553eb9f4e6d7f0fb7`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-sunday-propers-2027-01-17/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `c91f55863fd607445c899aed491df160d17e72cc07eea4c93ba12ac191923735` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `9f9d1cf90219e734e28e4155f46d1a680981203b05a4ec08d54cf825cea8ffb6` | `d42e2d3a081b7ca2e8196a3df9447b334ae7b0e29aeafc9a0af854ddee9e83e7` |
| research | 0 | PASS | `02dc120b80054660a516d2e906b6c5398f333d41e2427d16e4c46aaf40d1f09e` | `9f5c6449ed2e84d983f5677f7ef1adef56f8e52c6595c7b99ba66855952af4d0` |
| source-registration | 0 | PASS | `61b1943910d351d35ee02969de4c835cfff8a9a69e0b3ab44e43b5a5bc498a17` | `83534c0588d4d9b8edf675449d549c5ac861a0b9faf9a2a818aff0225a34d18f` |
| research-preflight | 0 | PASS | `761c44e89287de939dd3dacd63301bb294d95c74c9d512eeb6d92e00e013ecfd` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | PASS | `0c3bb892352d27b8c4ad9b103f3f69f608735e55654c05efef59296e374c6d1f` | `a49ee41ba47299cb0801d481d0070286dbdeb411929b94558f121fed2973740b` |
| author-study | 0 | PASS | `82e1409afbcdc1a193d7b5351f76e2f0d1a00157963cf0a402d7465460b1da2f` | `7674a058f5ae386fa3a465da8bd1a9fa68efd127614c137f24796c0447150fa3` |
| study-preflight | 0 | PASS | `0504165fea0777a5b91959fff9ad7638711e17f5a622ec9fa73b7d3cb9343572` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | PASS | `703bec8014a5a92484d1a2cdaa29d6702f2ff408cf29b0b9b207a0739612813a` | `1b9bd18ddc6327c3cb343aeaa54ac705478cf381d4fb74329fa68ca5ecd33625` |
| derive-synthesis | 0 | PASS | `809d36aa5ba0365d2068533bfbdb533a3f163bfb241af8fbaa48ada251e104a5` | `786c7ac0de1e103783de2fccff320e25bf5cb733b66b57b1b250e5f624d338d6` |
| synthesis-preflight | 0 | PASS | `18f0635e535719c106ac2a6579bb082c13c58f422f507586421cf4bf165848e2` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `fdd5f35e30baac87a3732bc510d1ea709459648d0a128c40bfaa39f13b35b100` | `831f62b52bdd3bc043c4d8bbe4ba01104219b2c689b82b183dfdbb00755cc0d8` |
| derive-synthesis | 1 | PASS | `e931718872ace2584621376f8b379a285f1c9ea4280a0c8dc01c405559a2255b` | `d379b7c3619d44ccd00886c080647566c38811a58236b78efff0b566afdc31a9` |
| synthesis-preflight | 1 | PASS | `991f0eb9825aa30626d96daa875073503c83dfc1cf017bf45bff00cb83fa0ac9` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | PASS | `0442c8e2146eb1d91e870de029af449a36a72bf09980dde8ba01f6841ad01b2d` | `51ff21c410b45ff050447bae688d90627d9d2fa2b4ef6eed3c6a1036bb5e780c` |
| derive-homily | 0 | PASS | `be799047a4ca0cf40156a291f471fbecc39e4aee48fe69303975f65e648eb77e` | `24db8b99aaa152230fac520709248a9f97cda568901bccd77d2114d9435354d2` |
| homily-preflight | 0 | PASS | `28f9e5d9d54b4577fcf9928eec13d9d5c02e73151e11ea9337f643cb77b492bd` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `24d9d3c45c2e1c35bd031f692efde8c4ae841dd42af26eb8118073f194495203` | `19858471a225a7b71768cdc3617ab0687587037d2d1b3b6cc2cd8628282312fa` |
| build-artifacts | 0 | PASS | `409e1f5e11be7e74700d8c44e341f64ef363c181866cb34b918900b0c5c89bb7` | `461f6a76b1f29aa00d8f808cde68673a09d19258dc46330b688d744304c0f7aa` |
| artifact-gates | 0 | PASS | `fa366d596176b8b9bc484ad7fa6243c7c7bd99b22c7d08393e68ca3a7e6ab5e9` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `e66a8d203f6d6e5db75a3fbcd351b55e08e9b6e9041b6e86e60e4da37c011897` | `4fdd538370f584fa57e523de7ed475acfbaa7ab306f4b468c74bae583b82112c` |
| web-review | 0 | PASS | `25c769bab9eacc628a8aedf97e02dcf260ee7d6b93bbcfea0eaf163c71674730` | `f2509838d6d40172861ce18d72f7cbc01c82a1a7a29ce5877ee654c838da4eda` |
| install-publication | 0 | PASS | `1495fa2a147266c7e031382dacee46cca89c160bace967c231a5a0216e412161` | `8516591f848089e210c3c33353b88f2728c70fb6a0ff2002af84e519d49879cb` |
| publication-gates | 0 | PASS | `c32f3b6a641e4db65357ee91a452648599c50e1efe3d7cf7798056cf13c7ec47` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 24 results over 24 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
