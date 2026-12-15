# Actual engine results

Workflow `proper-study`, version 22, digest `26fd63bbfbd4cb9d8f7edf329c000acd8b22a3e6ba13dcfaada20fc5b7349a74`.
Run `2ca6b1a2a55ba7c8`; seed commit `3a022c7c902f36c6c2fc9e39e1db6d8cfd3c9c10`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-sunday-propers-2026-12-20/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `d33dd9fb25be36e2c223facf39fbb4ab518160fb3745172971c2468ecddd7c53` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `8fbb0e1ebbe85ad5f62ebe5044f7468a202fb45c5245bc4ad1094360a56bd1e7` | `6612d7f1e7a394f1b18e6cf6ad649c90b92145e206c693201f7bc809a4c0b28f` |
| research | 0 | PASS | `0ffd9f7cdc65d593fd51424a4f2b1ba3da715d84399c03dda8347af96ad53536` | `8258e63487111a9d1e02f09850932d3a4b4880e7ba1acece6d1f0db7d57f8d43` |
| source-registration | 0 | PASS | `729f309757cedcb905b493ab2cd3d904d06aa9271a8912f4f157d332b0c20690` | `dfe1ce2f09f54eb1a0cdfe3057a707c7ee1b1438a84339a8a5da34fbae8dc4e4` |
| research-preflight | 0 | PASS | `f459265302c3684553590d21161550797bc915b0e351b0a7976b0283dd2f0e9d` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `d89300794c65955e35ec4d9eca8090e2469980cefd64e54120a11c5ca6491c3d` | `8fbc3b84dcba8ac71b05969d7e317342e99974aa2291b66e4a123b0e4f3d6ab3` |
| research | 1 | PASS | `8a9897076551788176cb92a36377808c3ad30aeb9f2e1c588621522aaa3de2ab` | `fa2700db17451196768ac472c29280e6247c4e8afd5cbb2791a999bdd4682c0a` |
| source-registration | 1 | PASS | `b96388dbe4c021878d174617454ebb4548b983ab1b53efcc372cb5a54dce7afb` | `3e153d99d4313821e0c87a8d45d6cf9a46a0738788efae5b090dd13bc42a05a7` |
| research-preflight | 1 | PASS | `1a519a350af52cba5e15e167800e988ee6b384f0a2f121918b5075992fcdeffe` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `2ac4e05f521838c7dd93d92757299ceb8a1c0b961955a70ffaf7fe58fa64b67c` | `64acdedff6a6fa68288f42a80746c9efd10c4cbed701df055ddfd162b5d3e00f` |
| author-study | 0 | PASS | `670f4f2e4571152df1297be835c9a463f185def1c2bd55c2819adc2083b995b6` | `331685df4b9d13cc1abdd95c57a28c05fe55c5453d4b5d829e9e4b6d97cf715b` |
| study-preflight | 0 | PASS | `5c3eb9113f09363e60a55401136a5d78510b0f13508bf20595767978d2e8bc9c` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `5a1d148ee609c23a8fe1d35e843ed63e1b4bfe51d34468dfa987760adc99e257` | `26422e2e6ed25c60577d5f14487e8eb99bc8554eb8e84bc369a9b6bb35757ed9` |
| author-study | 1 | PASS | `89049fef7444b740ef0642fb19d6f7509f5a9c154c765eebec2e1e3f4f9d6fda` | `e02a2392268a8edbd467a7d216e884be380bd6770aed3fe149e0082470da5eb3` |
| study-preflight | 1 | PASS | `9abfc45b5aea2054aa45d21461ec06729811e109f3f31998470f6e7f71ac4adb` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `9af3ccb87c4a9970ee9d0489c56bd3dd44b8b01ca9f162c9fdefa3d6fb0d0cb5` | `72b0e7acb4f603b8bbd697354472af49ffc7ce2041406d9403262411f28e1894` |
| derive-synthesis | 0 | PASS | `157c1db6d189749d11de3015e5e6515251745e625908016a97bc134ed1246ea4` | `0d93793581c94bb3bcd3100f9077b8928dc388c558673be416f790b7ac519f64` |
| synthesis-preflight | 0 | PASS | `62734cbc0560134a52a3c617a5b9fdbc832a315de4cc49571801d9559e2a9aba` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | PASS | `18ddfce263c590e0fc2241b9f9be28034741445a71be19f74a4e1f27eac3f8b8` | `225bdce2d0c53a273a7dbbebfe3bc8101db8d7484bcba4cf0863e5964bf951f5` |
| derive-homily | 0 | PASS | `aff4bfecb6ec444cc47c2d6175129b2185340ed03b4bc1449a0912c541769a83` | `95c93c77378675713ebbde1023381790f1a39b8d7d6e139bab70fdfc3ac59edf` |
| homily-preflight | 0 | PASS | `2b4ad2829ab7f260be0f47c257a0e19004eeb52dd33340b99385661da607cd69` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `6d40c256eed79f3cd9faf234e0b0b2a6952b54fe96e0aaa3daef0ef170784c98` | `5056d2e746480d355972a8aec37942f2615204f0adc8c5e4cfc14d391abb1f69` |
| build-artifacts | 0 | PASS | `4cc7210ef10a27da6fce4b27a102685d045d8673b044435eb6dc5533f9c5f01b` | `fdfdc4e527c16792729fe072bab50314a8ff4551e8ff8828785bf5051d83104e` |
| artifact-gates | 0 | PASS | `d5c55869352d4518d53a304282e1a0a2c055206453ebb7aa0933f06e712e6a50` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `81607ac2aff0d420384ee749d3de044fe492c87fbdf00f01d699fa7d62b1bd01` | `e4f2c84996c27cc01d63cb1713f45db6b56b304068b9fbfd2cd4560116f88225` |
| web-review | 0 | PASS | `b56708351d0901aaff0b2f43a54847f2fba79b007f775d6b9afa7712a99b5b1c` | `563774d4363812a29e6ba7cb14d6723f66dc80dd3707ab2d5dc28fdb6c028d1a` |
| install-publication | 0 | PASS | `878ed77eaffb794150bd049ed2df3514917f9beee5556aa60222c73645a772dc` | `f70c0e4d23940439203a7fa10a1ec306e8f0ed899cb486eeddcc7d1509534cc5` |
| publication-gates | 0 | PASS | `02d5357f927211f683f41c32fc6ae8b16e61b0e4dab96a9977e9610c8cec877d` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 28 results over 28 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
