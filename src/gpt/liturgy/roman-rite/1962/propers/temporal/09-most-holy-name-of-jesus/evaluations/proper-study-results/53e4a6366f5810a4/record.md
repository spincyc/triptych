# Actual engine results

Workflow `proper-study`, version 22, digest `26fd63bbfbd4cb9d8f7edf329c000acd8b22a3e6ba13dcfaada20fc5b7349a74`.
Run `53e4a6366f5810a4`; seed commit `3a022c7c902f36c6c2fc9e39e1db6d8cfd3c9c10`. Terminal disposition **ACCEPTED**.

The JSON files are exact engine-retained result bytes, copied after the run reached its terminal disposition. A stage's PASS records only its own completed work; publication acceptance is the terminal gate's. The engine supplies any `review_inputs` seal; workers do not author it. The interventions are the driver's records of host facts the packets do not carry, and the driver's account of every cycle is in `workflows/reviews/gpt-sunday-propers-2026-12-20/CYCLES.md`.

| Stage | Iteration | Disposition | Packet SHA-256 | Accepted result SHA-256 |
| --- | ---: | --- | --- | --- |
| scope-gate | 0 | PASS | `88b105a9496404e36fce23bfdec5ee8903c5d1012b56690e6db58c0e387045ff` | `c2c5dc73384dcaa82e6a0b0b6d655a49fd9f0d8345607513add762f6826c4e2d` |
| resolve-context | 0 | PASS | `804f7280a3f1794a6930cd97b90a635ab5027df16bd9255615c45e1fea9d4998` | `ce31d08a069175d8366496b84c2d191486990b63d8107bf5c0b8d3ec2b1997aa` |
| research | 0 | PASS | `00a4ac1cf7355c5ea800fe3c556e8b933d68d5b5bc406598d532e2a19a725d28` | `ddfe166b333330659a4a012f674c0b0a98cc14fe1395981ce983f952d5270e88` |
| source-registration | 0 | PASS | `cffad7d7083f24e2e98db839d344e1321a1ca8eecbad5f45c8099ca8a3060f67` | `a51da146a30f17ed63080c68f3a2e2bc5a583cb19fa258bd1b75a47ec4756851` |
| research-preflight | 0 | PASS | `e18c5fa9c4f54883a8fc5ec841df0a9c7c5f53c46e6eef52e73691654749b352` | `d9c4c5d71ce61eb0186e720a8b7c42807d1ab40d1053516f4841a9f45c9468f1` |
| research-review | 0 | CHANGES_REQUIRED | `cbf6134c8871c712a0aee1aae93cb0fc04b15a9b3e7c5cb436c7c039e5141b31` | `9531f0b49b6103a4bfd277dda47810b77de6ad19c278e84cacd1a28b803ed432` |
| research | 1 | PASS | `b0dbbd4181cb0334da84a0e42c82c62a530baa1c000970f433259f831b382c70` | `6b6eabde5b30b08433f3009da6d111052595c7ece3418ae3009bc82106bb5926` |
| source-registration | 1 | PASS | `6e5b277017ce1309be2d7be99606e2027d7bd4ba22330b6ee5dbf9c8c0831b2f` | `1cf4946d4e113c39eec33609be45cdc6baa73dd4b5d97eebcd9eec621f314649` |
| research-preflight | 1 | PASS | `777f7febabf2af07d2fef3d6e545ce0742fd548bfe0a6d9e4c50626b5a2a688a` | `3d41e3743c4cd6ecf837fcb791516f7a053ba74c59eeb7aa7a2100847f40b2c9` |
| research-review | 1 | PASS | `122d9aaa86a95f96618e033f14033fe11fb7e6bf4b8d4081d8664d0c9f247447` | `b8f4eedf753f8b7488adc86d7ef56d31de7fabeff387051eb38717bcceaafa0b` |
| author-study | 0 | PASS | `be0c1bf24ba80a921fecf479ef78ebed587290f3c36328f6e897bd2086a93c0f` | `64028563f4c8395a23f80e87804e9a9ed8d4554b5e7a714ed2aaa4ce87b980a8` |
| study-preflight | 0 | PASS | `c299f0f80186fb6721f8839d8ab532e6a66eff42f513edd37660b80ef374fb41` | `db4f430efb6baf21bb53a26e3ace3bc17674c5b6c4e65d8af259ee8366a0f0ae` |
| study-review | 0 | CHANGES_REQUIRED | `692ab21838667de4175f483b2049349f9d6f9ee860ae4feca6da2998d18ca0af` | `46608d9a1ad11838ae04c8c161eb7ec8a76927e383abe81736d5691722b03334` |
| author-study | 1 | PASS | `8d44c6d6f8a741a2c2c686f04813f626f2a82f5e62da8f72659044f764af4c3a` | `de4f60093c28472d1ddd73121441662c2f46a7af84593afa655b7e20d8fa58ad` |
| study-preflight | 1 | PASS | `748659c39b63f462f4774da86b18b80a8fa55f4a438dfb1e6fe4362e16d8a699` | `64cc916498497445157cff08a5427e9162b4d673fa3d872e7e211df5c9e04202` |
| study-review | 1 | PASS | `78827521bb3e36ad50df174cb0ff332f8ed8b35cf2c9320979fb79178a115ece` | `645534b4eb4b3af3884030516cb302ba15dc2fb97f86a7cc17d9297542c59e76` |
| derive-synthesis | 0 | PASS | `2b90f00be68b365247ff562e288d73f502c62359c4d67f90a797a089c248c17f` | `78e95fc9e81ab817b34a1bd91d87c354e1e276f6b364f8045508cffc101fae10` |
| synthesis-preflight | 0 | PASS | `4c4ec8201e19df009c4c78101a021b3228a20f4b785a3ec8cc1ec1164c9a8c99` | `67b87db41056e0690c03027475a5706f18334b8a627effc6e088c72dc2725ad3` |
| synthesis-review | 0 | CHANGES_REQUIRED | `91d25c4096c12a1b38c1e90bc51e40284da476817b982ac149f8af7574f62070` | `dbe0ff95f66027c4c696c47e5e685f0ca9c5aa92cdf79598b8e8fb084f3f3335` |
| derive-synthesis | 1 | PASS | `e1fc4da2f6d05c8f23ad0b6947c8b646c9ea41cc801edb408e181205bcebc0a0` | `5236df03358c941278f9b01500aa8fc438f35f4d00798561ac771f41960e923c` |
| synthesis-preflight | 1 | PASS | `4a0d892f471ab18a6b151b9834396ce18798b924c88cb446458d89785789350a` | `6e1973b0386d22a673b2f14206bbd01007c3c41624ed78abd9fac4f7055f4055` |
| synthesis-review | 1 | CHANGES_REQUIRED | `94e75b0446b684ecd92d10331a2d43ee50f02154caf2b28b7181c44c482d0201` | `2b5e4e9e38421a0b17cb4d75952027ef1571da5b2a29fde186531c3fa150dfde` |
| derive-synthesis | 2 | PASS | `bbaa85f118d14798e427b33d0c89f8d67d32bdbf4e11e2d55264cdaae73bd5c2` | `d0fd4995c41dd9eefa3d63bf501655eba6494e87ac684a76121c7c023b0fe167` |
| synthesis-preflight | 2 | PASS | `ff303806bd49e59e15bb9f2a428200eef3bf227c421f7faa82c5b451f6fd4cbb` | `42a2ff6eb1fbf1e3588bd868fb35cdfcf87527144fff18ceffdfdb4cefa15e04` |
| synthesis-review | 2 | PASS | `fe3ac5ffc767d2de13fc63938fd3afca9fe3d184255345d7c6417b52b7824e0b` | `97f804454d099c68187b1810af8d35488195248224918334591ce2358bf168da` |
| derive-homily | 0 | PASS | `be784fabd5274ebef4913ec44eabe2b0b743b73a6a737ae359af64f65d26ae80` | `b06cd76d1ef26d3434902cce21768b8255ae92fd4e81f72d93f290d1d224bae7` |
| homily-preflight | 0 | PASS | `e2042f9e4fd49ed48120453dab525f04edb1c177c3d0822adc056fa764bde25d` | `38c3abc374b62eb01fe47799b263dc88821ecda5d4aac8a36d1adbda83d9b628` |
| homily-review | 0 | PASS | `9c0eb34701140c4322c727555e99c3b1ec78b3d7fc7748da6b5d7253a39f08e0` | `f2fd56ac2fb3c6da1037950cfc110ebed7ce4956b76271cb51cddda4eefa8c5c` |
| build-artifacts | 0 | PASS | `089ade3c1085b65a5a2d5febe2f345ff0228bcd97502d27029dbae7898f19001` | `f97685fb4f2aa28a44ec174c8f429e2ad10171251bff3a5c57da8cad1e4421af` |
| artifact-gates | 0 | PASS | `7af62e31c45f39fa982299275741e02ee5375ffd44b2bb9ec0489fe38a4d665e` | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web | 0 | PASS | `472491b5c4fa4fbd8c86fd77d70c4c04e5f2cd26f2b4efca530154916e566177` | `ace8a62ab50093101317b653b18e81df5e4acb433849ed0387a35b08fa721c22` |
| web-review | 0 | PASS | `40a3beac82f68a9261f7679c1a1c3501f33dfa76371838605c2cd8b1e007c3e2` | `81876425a84066e681261f527c7a494223794caf21264c8e39ba6b76d352ec66` |
| install-publication | 0 | PASS | `f2f1386975fd21e7898e29c0f26efc0e2640660f89c209384665d51e38b19cc8` | `2ae62ab92809302bfb48411e5ced873020626414908d3a705739f72f7e8278f2` |
| publication-gates | 0 | PASS | `5816a3106a405ebb94537e4f533d205d8f973fedb0d28996df903d238892509a` | `87e27f47187bceefeff0205ab007611fe381e50491f82a337afa2b2f1cdd7d2a` |

The run recorded 34 results over 34 packets, all of which are preserved verbatim under `packets/`.

The run recorded no manual intervention, so there is no `interventions/` directory.

`terminal-status.json` and `terminal-replay.json` are the engine's own terminal records. A terminal replay reports `deterministic: null` by design and checks the saved packet's integrity, which it confirms.
